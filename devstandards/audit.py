"""Run pip-audit with the advisory ignores that every repo shares.

pip-audit takes ignores only as command-line options, so this turns the shared
list into options. Keeping the list here saves repeating it in every repo.
"""

import logging
import subprocess
import sys
import tomllib
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, fields
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

from devstandards.errors import BootstrapError
from devstandards.layout import STANDARDS_DIR

LOGGER = logging.getLogger(__name__)

IGNORES_FILE = STANDARDS_DIR / "audit-ignores.toml"
IGNORE_TABLE = "ignore"
IGNORE_OPTION = "--ignore-vuln"
# Distinct from pip-audit's own exit code 1, which means it found something.
EXIT_BAD_IGNORES = 2


@dataclass(frozen=True)
class IgnoredAdvisory:
    """An advisory with no fixed release, and when to look at it again."""

    id: str
    package: str
    reason: str
    review: date


def load_ignores(path: Path = IGNORES_FILE) -> list[IgnoredAdvisory]:
    """Read the shared ignores, rejecting any incomplete entry."""
    try:
        entries = tomllib.loads(path.read_text(encoding="utf-8")).get(
            IGNORE_TABLE, []
        )
    except (OSError, tomllib.TOMLDecodeError) as error:
        msg = f"cannot read {path.name}: {error}"
        raise BootstrapError(msg) from error
    return [_parse_entry(entry, path.name) for entry in entries]


def _parse_entry(entry: dict[str, Any], source: str) -> IgnoredAdvisory:
    """Build one ignore, checking its keys and their types."""
    expected = {field.name: field.type for field in fields(IgnoredAdvisory)}
    valid = entry.keys() == expected.keys() and all(
        type(entry[key]) is kind and entry[key]
        for key, kind in expected.items()
    )
    if not valid:
        msg = (
            f"{source}: {entry} needs id, package and reason as text, and "
            f"review as a date"
        )
        raise BootstrapError(msg)
    return IgnoredAdvisory(**entry)


def ignore_options(ignores: Iterable[IgnoredAdvisory]) -> list[str]:
    """Return the pip-audit options that ignore these advisories."""
    return [
        option for ignored in ignores for option in (IGNORE_OPTION, ignored.id)
    ]


def report_ignores(ignores: Iterable[IgnoredAdvisory], today: date) -> None:
    """Log what is ignored, so a passing audit never hides it."""
    for ignored in ignores:
        LOGGER.info(
            "ignoring %s (%s): %s", ignored.id, ignored.package, ignored.reason
        )
        if ignored.review < today:
            LOGGER.warning(
                "%s was due for review on %s: remove it from %s if a fixed "
                "release exists, or set a new date",
                ignored.id,
                ignored.review,
                IGNORES_FILE.name,
            )


def main(options: Sequence[str]) -> int:
    """Audit the current environment; return pip-audit's exit code."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    try:
        ignores = load_ignores()
    except BootstrapError as error:
        LOGGER.error("%s", error)  # noqa: TRY400  # user-facing message, no traceback
        return EXIT_BAD_IGNORES
    report_ignores(ignores, datetime.now(tz=UTC).date())
    command = [
        sys.executable,
        "-m",
        "pip_audit",
        *ignore_options(ignores),
        *options,
    ]
    return subprocess.run(command, check=False).returncode  # noqa: S603  # options come from tox.toml
