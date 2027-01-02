# Graph Report - dev-standards  (2027-01-02)

## Corpus Check
- 41 files · ~19,144 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: .toml 6, (none) 5, .lock 1)

## Summary
- 665 nodes · 1496 edges · 34 communities (29 shown, 5 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 36 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ed5b9b15`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_cli.py
- test_ci.py
- tomllib
- Process and tooling
- remove_array_items
- test_apply.py
- gaps
- checks.py
- dependency_groups.py
- add_lines
- join_sections
- on
- on
- BootstrapError
- test_line_merge.py
- default.json
- lookup
- tox_departures
- test_templates.py
- split_sections
- test_layout.py
- hooks
- /dev-standards-comply
- _has_keys
- remove_tables
- renovate.json
- templates/renovate.json
- Changelog
- AGENTS.md
- dev-standards
- drop_redundant_ruff_settings
- read_text
- use_hatchling

## God Nodes (most connected - your core abstractions)
1. `BootstrapError` - 34 edges
2. `lookup()` - 27 edges
3. `gaps()` - 25 edges
4. `apply_templates()` - 24 edges
5. `render_workflow()` - 22 edges
6. `read_text()` - 21 edges
7. `split_sections()` - 21 edges
8. `RepoState` - 18 edges
9. `read_pyproject()` - 17 edges
10. `load_state()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `TestUpdatePyproject` --uses--> `BootstrapError`  [INFERRED]
  tests/test_apply.py → devstandards/errors.py
- `test_anything_outside_the_patterns_is_refused()` --uses--> `BootstrapError`  [INFERRED]
  tests/test_ci.py → devstandards/errors.py
- `TestDiscoverRepo` --uses--> `BootstrapError`  [INFERRED]
  tests/test_cli.py → devstandards/errors.py
- `test_read_pyproject_reports_invalid_toml()` --uses--> `BootstrapError`  [INFERRED]
  tests/test_layout.py → devstandards/errors.py
- `test_main_fails_on_a_bad_list()` --uses--> `IgnoredAdvisory`  [INFERRED]
  tests/test_audit.py → devstandards/audit.py

## Import Cycles
- None detected.

## Communities (34 total, 5 thin omitted)

### Community 0 - "test_cli.py"
Cohesion: 0.06
Nodes (19): discover_repo(), install_environment(), main(), Options, parse_args(), report(), run(), install_standards() (+11 more)

### Community 1 - "test_ci.py"
Cohesion: 0.08
Nodes (24): _apt(), ci_config(), _env(), _invalid(), middle_versions(), _playwright(), render_workflow(), _services() (+16 more)

### Community 2 - "tomllib"
Cohesion: 0.16
Nodes (9): Redundancy, redundant_settings(), repo_wide_ignores(), parse(), settings(), test_describes_whole_settings_and_entries(), test_finds_settings_the_shared_config_provides(), test_keeps_local_overrides() (+1 more)

### Community 3 - "Process and tooling"
Cohesion: 0.06
Nodes (31): Adopt in a repo, dev-standards, Develop dev-standards, Existing repos, Ignore an advisory everywhere, Update a repo, Why these choices, Code (+23 more)

### Community 4 - "remove_array_items"
Cohesion: 0.17
Nodes (5): _key_lines(), remove_array_items(), remove_key(), section_text(), TestKeyEdits

### Community 5 - "test_apply.py"
Cohesion: 0.10
Nodes (15): _add_per_file_ignores(), apply_templates(), configure_ruff(), copy_template(), ensure_import(), pin_minor_versions(), Transform, update_pyproject() (+7 more)

### Community 6 - "gaps"
Cohesion: 0.13
Nodes (16): load_state(), run_checks(), append(), conforming(), edit(), gaps(), test_conforming_repo_has_no_gaps(), test_pyproject_gaps() (+8 more)

### Community 7 - "checks.py"
Cohesion: 0.13
Nodes (10): Check, check_agent_files(), check_enforced_settings(), check_line_merged_files(), check_pyproject_tables(), check_pyright_venv(), check_python_version_file(), check_ruff_redundancy() (+2 more)

### Community 8 - "dependency_groups.py"
Cohesion: 0.11
Nodes (18): merge_dependency_groups(), check_dependency_groups(), group_entries(), Groups, merge(), normalise(), render(), _requirements_by_name() (+10 more)

### Community 9 - "add_lines"
Cohesion: 0.18
Nodes (5): add_lines(), append_table(), replace_table(), toml_key(), TestEditing

### Community 10 - "join_sections"
Cohesion: 0.20
Nodes (5): _edit_section(), join_sections(), rename_key(), _replace_keeping_spacing(), Section

### Community 11 - "on"
Cohesion: 0.10
Nodes (20): TOX_SKIP_ENV, jobs, tox, name, on, pull_request, schedule, workflow_dispatch (+12 more)

### Community 12 - "on"
Cohesion: 0.10
Nodes (19): TOX_SKIP_ENV, jobs, tox, name, on, pull_request, schedule, workflow_dispatch (+11 more)

### Community 13 - "BootstrapError"
Cohesion: 0.08
Nodes (16): ignore_options(), IgnoredAdvisory, load_ignores(), main(), _parse_entry(), report_ignores(), BootstrapError, ignores_file() (+8 more)

### Community 14 - "test_line_merge.py"
Cohesion: 0.24
Nodes (9): merge(), missing_entries(), _rules(), template_rules(), test_gitattributes_marks_graphify_output_as_generated(), test_merge_appends_only_missing_rules(), test_merge_creates_file_when_absent(), test_merge_leaves_complete_file_alone() (+1 more)

### Community 15 - "default.json"
Cohesion: 0.11
Nodes (18): config:recommended, description, extends, lockFileMaintenance, automerge, description, enabled, schedule (+10 more)

### Community 16 - "lookup"
Cohesion: 0.17
Nodes (7): check_build(), check_ruff(), module_name(), lookup(), lookup_list(), lookup_table(), TestLookup

### Community 17 - "tox_departures"
Cohesion: 0.20
Nodes (5): check_template_files(), _drop_ignores(), tox_departures(), _tox_gaps(), _without_ignores()

### Community 18 - "test_templates.py"
Cohesion: 0.13
Nodes (13): toml_value(), minimum(), test_minimum_does_not_install_from_the_lock(), test_minimum_installs_nothing_before_its_own_resolution(), test_minimum_resolves_package_and_tests_in_one_step(), test_minimum_runs_by_default(), test_minimum_uses_the_oldest_supported_python(), test_no_env_replaces_the_coverage_setting() (+5 more)

### Community 19 - "split_sections"
Cohesion: 0.19
Nodes (5): add_missing_tables(), split_sections(), table_names(), TestAddMissingTables, TestSplitSections

### Community 20 - "test_layout.py"
Cohesion: 0.17
Nodes (10): package_name(), read_pyproject(), render(), test_minor_version(), test_module_name(), test_package_name_falls_back_to_directory(), test_package_name_prefers_project_name(), test_read_pyproject_reports_invalid_toml() (+2 more)

### Community 21 - "hooks"
Cohesion: 0.18
Nodes (10): entry, id, language, name, pass_filenames, types, types_or, repos (+2 more)

### Community 22 - "/dev-standards-comply"
Cohesion: 0.20
Nodes (9): 1. Preflight, 2. Update the submodule and find the delta, 3. Classify the standards, 4. Audit, 5. Decide what to change, 6. Apply, 7. Verify, 8. Report (+1 more)

### Community 23 - "_has_keys"
Cohesion: 0.23
Nodes (5): _has_keys(), _insert(), _is_trivia(), _section_start(), _table_name()

### Community 24 - "remove_tables"
Cohesion: 0.20
Nodes (4): _code_part(), remove_tables(), _value_end(), _without_items()

### Community 25 - "renovate.json"
Cohesion: 0.40
Nodes (4): extends, github>markjamie/dev-standards//renovate/default, packageRules, $schema

### Community 26 - "templates/renovate.json"
Cohesion: 0.50
Nodes (3): extends, github>markjamie/dev-standards//renovate/default, $schema

### Community 31 - "drop_redundant_ruff_settings"
Cohesion: 0.28
Nodes (3): drop_pyright_venv(), drop_redundant_ruff_settings(), TestDropRedundantSettings

### Community 32 - "read_text"
Cohesion: 0.29
Nodes (4): check_ruff_ignores(), check_tox_config(), read_text(), load_shared()

## Knowledge Gaps
- **4 isolated node(s):** `dev-standards`, `config:recommended`, `github>markjamie/dev-standards//renovate/default`, `github>markjamie/dev-standards//renovate/default`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 249 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BootstrapError` connect `BootstrapError` to `test_cli.py`, `test_ci.py`, `test_apply.py`, `test_layout.py`, `use_hatchling`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `BootstrapError` (e.g. with `main()` and `main()`) actually correct?**
  _`BootstrapError` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `dev-standards`, `config:recommended`, `github>markjamie/dev-standards//renovate/default` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_cli.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05960755275823769 - nodes in this community are weakly interconnected._
- **Why does `apply_templates()` connect `test_apply.py` to `test_cli.py`, `test_ci.py`, `gaps`, `test_line_merge.py`, `test_layout.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `test_ci.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08313725490196078 - nodes in this community are weakly interconnected._
- **Why does `lookup()` connect `lookup` to `test_ci.py`, `tomllib`, `test_apply.py`, `checks.py`, `add_lines`, `split_sections`, `test_layout.py`, `_has_keys`, `drop_redundant_ruff_settings`, `read_text`, `use_hatchling`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._