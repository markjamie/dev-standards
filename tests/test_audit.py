"""The audit must pass on the shared ignores, and only those."""

import logging
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

from devstandards import audit
from devstandards.audit import IgnoredAdvisory, load_ignores, report_ignores
from devstandards.errors import BootstrapError

ENTRY = """\
[[ignore]]
id = "CVE-1"
package = "demo"
reason = "No fix."
review = 2027-01-31
"""
IGNORED = IgnoredAdvisory("CVE-1", "demo", "No fix.", date(2027, 1, 31))


@pytest.fixture
def ignores_file(tmp_path: Path) -> Path:
    path = tmp_path / "audit-ignores.toml"
    path.write_text(ENTRY, encoding="utf-8")
    return path


def test_shared_file_is_valid_and_has_no_duplicates() -> None:
    # A mistake here would break the audit in every repo at once.
    ids = [ignored.id for ignored in load_ignores()]
    assert len(ids) == len(set(ids))


def test_reads_an_entry(ignores_file: Path) -> None:
    assert load_ignores(ignores_file) == [IGNORED]


def test_the_list_may_be_empty(ignores_file: Path) -> None:
    ignores_file.write_text("# None\n", encoding="utf-8")
    assert load_ignores(ignores_file) == []


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ('reason = "No fix."\n', ""),
        ('reason = "No fix."', 'reason = ""'),
        ("2027-01-31", '"soon"'),
        ("package =", "packages ="),
        ("[[ignore]]", "[[ignore"),
    ],
)
def test_rejects_an_incomplete_entry(
    ignores_file: Path, old: str, new: str
) -> None:
    ignores_file.write_text(ENTRY.replace(old, new), encoding="utf-8")
    with pytest.raises(BootstrapError, match=r"audit-ignores\.toml"):
        load_ignores(ignores_file)


@pytest.mark.parametrize(
    ("today", "overdue"),
    [(date(2027, 1, 31), False), (date(2027, 2, 1), True)],
)
def test_reminds_once_the_review_date_has_passed(
    caplog: pytest.LogCaptureFixture, today: date, overdue: bool
) -> None:
    caplog.set_level(logging.INFO)
    report_ignores([IGNORED], today)
    assert "ignoring CVE-1 (demo): No fix." in caplog.text
    assert ("due for review" in caplog.text) is overdue


def test_main_passes_ignores_and_options_to_pip_audit(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    commands: list[list[str]] = []

    def fake_run(
        command: list[str], *, check: bool
    ) -> subprocess.CompletedProcess[str]:
        commands.append(command)
        return subprocess.CompletedProcess(command, 1)

    monkeypatch.setattr(audit, "load_ignores", lambda: [IGNORED])
    monkeypatch.setattr(subprocess, "run", fake_run)
    # pip-audit's failure must reach tox, or the audit would always pass.
    assert audit.main(["--ignore-vuln", "CVE-2"]) == 1
    ignores = ["--ignore-vuln", "CVE-1", "--ignore-vuln", "CVE-2"]
    assert commands == [[sys.executable, "-m", "pip_audit", *ignores]]


def test_main_fails_on_a_bad_list(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail() -> list[IgnoredAdvisory]:
        msg = "bad"
        raise BootstrapError(msg)

    monkeypatch.setattr(audit, "load_ignores", fail)
    assert audit.main([]) == audit.EXIT_BAD_IGNORES
