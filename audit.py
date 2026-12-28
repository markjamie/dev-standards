"""Run pip-audit, ignoring the advisories listed in audit-ignores.toml.

Run by the audit tox environment, from inside the repo to audit:
python .dev-standards/audit.py [pip-audit options]
"""

import sys

# Keep the submodule clean: bytecode caches would show as changes in the parent
# repo.
sys.dont_write_bytecode = True

from devstandards.audit import main  # noqa: E402  # must follow the line above

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
