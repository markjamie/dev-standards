"""The shared Renovate preset must never hold back security fixes."""

import json
from typing import Any

from devstandards.layout import STANDARDS_DIR

PRESET: dict[str, Any] = json.loads(
    (STANDARDS_DIR / "renovate" / "default.json").read_text(encoding="utf-8")
)


def test_security_fixes_override_the_rules_that_disable_updates() -> None:
    # Most fixes only move uv.lock, and a package rule turns such updates off.
    # Renovate raises them anyway only if vulnerabilityAlerts says enabled.
    lockfile_rules = [
        rule
        for rule in PRESET["packageRules"]
        if rule.get("matchJsonata") == ["isLockfileUpdate = true"]
    ]
    assert [rule["enabled"] for rule in lockfile_rules] == [False]
    assert PRESET["vulnerabilityAlerts"]["enabled"] is True


def test_lock_file_refresh_makes_the_updates_the_batch_leaves_out() -> None:
    assert PRESET["lockFileMaintenance"]["enabled"] is True
