from pathlib import Path

import pytest

from devstandards.layout import LINE_MERGED_FILES, TEMPLATES_DIR
from devstandards.line_merge import HEADER, merge, missing_entries

merged_files = pytest.mark.parametrize("name", LINE_MERGED_FILES)


def template_rules(name: str) -> list[str]:
    lines = (TEMPLATES_DIR / name).read_text(encoding="utf-8").splitlines()
    return [line for line in lines if line and not line.startswith("#")]


def test_missing_entries_treats_trailing_slash_as_equal(
    tmp_path: Path,
) -> None:
    (tmp_path / ".gitignore").write_text(
        ".venv\n__pycache__\n", encoding="utf-8"
    )
    missing = missing_entries(tmp_path, ".gitignore")
    assert ".venv/" not in missing
    assert "__pycache__/" not in missing
    assert ".env" in missing


@merged_files
def test_merge_appends_only_missing_rules(tmp_path: Path, name: str) -> None:
    kept = template_rules(name)[0]
    (tmp_path / name).write_text(f"# mine\n{kept}\nlocal\n", encoding="utf-8")
    merge(tmp_path, name)
    text = (tmp_path / name).read_text(encoding="utf-8")
    assert text.startswith(f"# mine\n{kept}\nlocal\n")
    assert text.count(kept + "\n") == 1
    assert missing_entries(tmp_path, name) == []


@merged_files
def test_merge_creates_file_when_absent(tmp_path: Path, name: str) -> None:
    merge(tmp_path, name)
    text = (tmp_path / name).read_text(encoding="utf-8")
    assert text.startswith(HEADER)
    assert text.splitlines()[1:] == template_rules(name)


@merged_files
def test_merge_leaves_complete_file_alone(tmp_path: Path, name: str) -> None:
    complete = "\n".join(template_rules(name)) + "\n"
    (tmp_path / name).write_text(complete, encoding="utf-8")
    merge(tmp_path, name)
    assert (tmp_path / name).read_text(encoding="utf-8") == complete


def test_gitattributes_marks_graphify_output_as_generated() -> None:
    assert "graphify-out/** linguist-generated=true" in template_rules(
        ".gitattributes"
    )
