"""Merge template lines into a repo's line-based git files.

.gitignore and .gitattributes both hold one rule per line, so one merge serves
every file in LINE_MERGED_FILES.
"""

import logging
from pathlib import Path

from devstandards.layout import TEMPLATES_DIR, read_text

LOGGER = logging.getLogger(__name__)

HEADER = "# Added by dev-standards"


def _rules(text: str) -> list[str]:
    """Return the non-blank, non-comment lines of a file."""
    lines = (line.strip() for line in text.splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def missing_entries(root: Path, name: str) -> list[str]:
    """List template rules the repo's copy of a file lacks."""
    # "x" and "x/" both ignore a directory named x, so treat them as the same
    # entry.
    present = {line.rstrip("/") for line in _rules(read_text(root / name))}
    template = (TEMPLATES_DIR / name).read_text(encoding="utf-8")
    return [
        line for line in _rules(template) if line.rstrip("/") not in present
    ]


def merge(root: Path, name: str) -> None:
    """Append the template rules the repo does not already have."""
    missing = missing_entries(root, name)
    if not missing:
        LOGGER.info("%s already covers the template", name)
        return
    destination = root / name
    block = "\n".join([HEADER, *missing])
    existing = read_text(destination).rstrip()
    destination.write_text(
        f"{existing}\n\n{block}\n".lstrip(), encoding="utf-8"
    )
    LOGGER.info("%s: added %s", name, " ".join(missing))
