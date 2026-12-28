import re
from pathlib import Path
from typing import Any

import pytest

from devstandards.apply import apply_templates
from devstandards.checks import load_state, run_checks
from devstandards.ci import middle_versions, render_workflow
from devstandards.errors import BootstrapError
from devstandards.layout import (
    CI_WORKFLOW,
    STANDARDS_DIR,
    read_pyproject,
    render_for_repo,
    render_template,
)
from repos import CHECKOUT, PACKAGE

TEMPLATE = render_template(CI_WORKFLOW, CHECKOUT, PACKAGE)

FULL = {
    "services": ["postgres:16"],
    "apt": ["libpango-1.0-0", "libpangoft2-1.0-0"],
    "playwright": ["chromium"],
    "env": {"DJANGO_SECRET_KEY": "ci-only", "POSTGRES_HOST": "localhost"},
}


def with_ci(config: dict[str, Any]) -> dict[str, Any]:
    return {"tool": {"dev-standards": {"ci": config}}}


def test_repo_without_additions_gets_the_template_unchanged() -> None:
    # Other repos must see no difference when they update the submodule.
    assert render_for_repo(CI_WORKFLOW, CHECKOUT, PACKAGE, {}) == TEMPLATE
    assert render_workflow(TEMPLATE, {"tool": {"ruff": {}}}) == TEMPLATE
    assert render_workflow(TEMPLATE, with_ci({})) == TEMPLATE


def test_other_templates_ignore_ci_additions() -> None:
    expected = render_template("tox.toml", CHECKOUT, PACKAGE)
    assert (
        render_for_repo("tox.toml", CHECKOUT, PACKAGE, with_ci(FULL))
        == expected
    )


def test_additions_go_into_the_job_and_before_tox() -> None:
    text = render_workflow(TEMPLATE, with_ci(FULL))
    lines = text.splitlines()
    runs_on = lines.index("    runs-on: ubuntu-latest")
    assert lines[runs_on + 1] == "    services:"
    assert "        image: postgres:16" in lines
    assert '      DJANGO_SECRET_KEY: "ci-only"' in lines
    apt = next(i for i, line in enumerate(lines) if "apt-get install" in line)
    browsers = next(
        i for i, line in enumerate(lines) if "playwright install" in line
    )
    tox = lines.index("      - run: tox")
    assert apt < browsers < tox
    assert "libpango-1.0-0 libpangoft2-1.0-0" in lines[apt]
    assert "--only-group test" in lines[browsers]
    # The template is all there, in order; the additions only add lines.
    remaining = iter(lines)
    assert all(
        any(line == template_line for line in remaining)
        for template_line in TEMPLATE.splitlines()
    )
    assert len(lines) > len(TEMPLATE.splitlines())


def test_postgres_defaults_to_a_current_version() -> None:
    text = render_workflow(TEMPLATE, with_ci({"services": ["postgres"]}))
    assert "        image: postgres:17\n" in text


@pytest.mark.parametrize(
    "config",
    [
        {"services": ["mysql"]},
        {"services": ["postgres:17; rm -rf /"]},
        {"services": ["postgres", "postgres:16"]},
        {"apt": ["pango && curl evil"]},
        {"apt": "libpango-1.0-0"},
        {"playwright": ["chrome"]},
        {"env": {"lower_case": "x"}},
        {"env": {"KEY": "two\nlines"}},
        {"env": {"KEY": 1}},
        {"env": ["KEY"]},
        {"run": ["make test"]},
    ],
)
def test_anything_outside_the_patterns_is_refused(
    config: dict[str, Any],
) -> None:
    with pytest.raises(BootstrapError):
        render_workflow(TEMPLATE, with_ci(config))


def test_env_values_are_quoted_safely() -> None:
    text = render_workflow(TEMPLATE, with_ci({"env": {"KEY": 'a "b": c # d'}}))
    assert '      KEY: "a \\"b\\": c # d"\n' in text


def test_bootstrap_writes_and_checks_accept_the_additions(
    new_repo: Path,
) -> None:
    with (new_repo / "pyproject.toml").open("a", encoding="utf-8") as handle:
        handle.write(
            '\n[tool.dev-standards.ci]\nservices = ["postgres"]\n'
            'env = { DATABASE_HOST = "localhost" }\n'
        )
    apply_templates(new_repo, CHECKOUT, force=False)
    written = (new_repo / CI_WORKFLOW).read_text(encoding="utf-8")
    assert "image: postgres:17" in written
    assert run_checks(load_state(new_repo, CHECKOUT)) == []


def test_check_reports_a_workflow_missing_its_additions(
    new_repo: Path,
) -> None:
    apply_templates(new_repo, CHECKOUT, force=False)
    with (new_repo / "pyproject.toml").open("a", encoding="utf-8") as handle:
        handle.write('\n[tool.dev-standards.ci]\nservices = ["postgres"]\n')
    found = run_checks(load_state(new_repo, CHECKOUT))
    assert any(gap.startswith(f"{CI_WORKFLOW} differs") for gap in found)


def _skip_env(workflow: str) -> str:
    """The TOX_SKIP_ENV expression on the workflow's tox step."""
    lines = workflow.splitlines()
    tox = lines.index("      - run: tox")
    assert lines[tox + 1] == "        env:"
    (setting,) = [
        line
        for line in lines[tox:]
        if line.strip().startswith("TOX_SKIP_ENV:")
    ]
    return setting.split(":", 1)[1].strip()


def _skipped(workflow: str, environments: list[str]) -> list[str]:
    """The environments a pull request skips under this workflow."""
    skip = re.compile(_skip_env(workflow).split("'")[3])
    return [name for name in environments if skip.match(name)]


def supporting(requires_python: str) -> dict[str, Any]:
    return {"project": {"requires-python": requires_python}}


def test_pull_requests_skip_the_weekly_environments() -> None:
    # The minimum run and the middle Pythons repeat the whole test suite, and
    # an audit fails when an advisory is published rather than when the code
    # changes. The weekly schedule and a manual run still include them all.
    text = render_workflow(TEMPLATE, supporting(">=3.12,<3.16"))
    pythons = ["3.12", "3.13", "3.14", "3.15"]
    others = ["lint", "web", "minimum", "audit", "web-audit"]
    assert _skipped(text, pythons) == ["3.13", "3.14"]
    assert _skipped(text, others) == ["minimum", "audit", "web-audit"]
    # An empty string is falsy in GitHub expressions, so "^$", which matches
    # no environment, stands for "skip nothing".
    expression = _skip_env(text)
    assert expression.startswith("${{ github.event_name == 'pull_request' &&")
    assert expression.endswith("|| '^$' }}")


@pytest.mark.parametrize(
    ("requires_python", "middle"),
    [
        (">=3.12,<3.16", ["3.13", "3.14"]),
        (">=3.12, <3.15", ["3.13"]),
        (">=3.12,<3.14", []),
        (">=3.13,<3.14", []),  # skipping 3.13 would leave no tests at all
        (">=3.12", []),
        ("==3.13.*", []),
    ],
)
def test_oldest_and_newest_python_always_run(
    requires_python: str, middle: list[str]
) -> None:
    assert middle_versions(supporting(requires_python)) == middle


def test_a_merge_does_not_repeat_the_pull_request_run() -> None:
    assert "  pull_request:\n" in TEMPLATE
    assert "  push:" not in TEMPLATE


def test_additions_keep_the_skip_on_the_tox_step() -> None:
    assert _skip_env(render_workflow(TEMPLATE, with_ci(FULL))) == _skip_env(
        TEMPLATE
    )


def test_own_ci_skips_the_same_environments_as_the_template() -> None:
    own = (STANDARDS_DIR / CI_WORKFLOW).read_text(encoding="utf-8")
    expected = render_workflow(TEMPLATE, read_pyproject(STANDARDS_DIR))
    assert _skip_env(own) == _skip_env(expected)
