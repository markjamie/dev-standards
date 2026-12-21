# Graph Report - dev-standards  (2026-12-21)

## Corpus Check
- 37 files · ~17,508 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 5, .lock 1)

## Summary
- 612 nodes · 1356 edges · 31 communities (26 shown, 5 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 31 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `51ad2e5a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_cli.py
- test_ci.py
- test_apply.py
- tomllib
- Process and tooling
- gaps
- checks.py
- apply.py
- on
- on
- _has_keys
- test_layout.py
- test_ruff_config.py
- split_sections
- test_line_merge.py
- remove_array_items
- lookup
- add_lines
- merge_dependency_groups
- test_templates.py
- default.json
- hooks
- /dev-standards-comply
- read_pyproject
- renovate.json
- templates/renovate.json
- Changelog
- AGENTS.md
- dev-standards
- test_toml_text.py

## God Nodes (most connected - your core abstractions)
1. `BootstrapError` - 26 edges
2. `lookup()` - 26 edges
3. `apply_templates()` - 24 edges
4. `gaps()` - 23 edges
5. `read_text()` - 21 edges
6. `split_sections()` - 21 edges
7. `RepoState` - 18 edges
8. `render_workflow()` - 18 edges
9. `merge_dependency_groups()` - 15 edges
10. `load_state()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `TestUpdatePyproject` --uses--> `BootstrapError`  [INFERRED]
  tests/test_apply.py → devstandards/errors.py
- `test_anything_outside_the_patterns_is_refused()` --uses--> `BootstrapError`  [INFERRED]
  tests/test_ci.py → devstandards/errors.py
- `test_read_pyproject_reports_invalid_toml()` --uses--> `BootstrapError`  [INFERRED]
  tests/test_layout.py → devstandards/errors.py
- `conforming()` --calls--> `apply_templates()`  [EXTRACTED]
  tests/test_checks.py → devstandards/apply.py
- `test_setuptools_repo_after_bootstrap()` --calls--> `apply_templates()`  [EXTRACTED]
  tests/test_checks.py → devstandards/apply.py

## Import Cycles
- None detected.

## Communities (31 total, 5 thin omitted)

### Community 0 - "test_cli.py"
Cohesion: 0.06
Nodes (20): discover_repo(), install_environment(), main(), Options, parse_args(), report(), run(), BootstrapError (+12 more)

### Community 1 - "test_ci.py"
Cohesion: 0.09
Nodes (23): load_state(), run_checks(), _apt(), ci_config(), _invalid(), _playwright(), render_workflow(), _services() (+15 more)

### Community 2 - "test_apply.py"
Cohesion: 0.16
Nodes (10): apply_templates(), copy_template(), ensure_import(), pin_minor_versions(), update_pyproject(), render_template(), read(), TestApplyTemplates (+2 more)

### Community 3 - "tomllib"
Cohesion: 0.15
Nodes (16): check_dependency_groups(), group_entries(), Groups, merge(), normalise(), render(), _requirements_by_name(), resolved_packages() (+8 more)

### Community 4 - "Process and tooling"
Cohesion: 0.06
Nodes (30): Adopt in a repo, dev-standards, Develop dev-standards, Existing repos, Update a repo, Why these choices, Code, Definition of done (+22 more)

### Community 5 - "gaps"
Cohesion: 0.19
Nodes (12): append(), conforming(), edit(), gaps(), test_conforming_repo_has_no_gaps(), test_pyproject_gaps(), test_settings_above_the_minimum_pass(), test_setuptools_repo_after_bootstrap() (+4 more)

### Community 6 - "checks.py"
Cohesion: 0.11
Nodes (14): Check, check_agent_files(), check_enforced_settings(), check_line_merged_files(), check_pyproject_tables(), check_pyright_venv(), check_python_version_file(), check_ruff_ignores() (+6 more)

### Community 7 - "apply.py"
Cohesion: 0.16
Nodes (3): Transform, _env(), minor_version()

### Community 8 - "on"
Cohesion: 0.09
Nodes (22): TOX_SKIP_ENV, jobs, tox, name, on, pull_request, push, schedule (+14 more)

### Community 9 - "on"
Cohesion: 0.09
Nodes (21): TOX_SKIP_ENV, jobs, tox, name, on, pull_request, push, schedule (+13 more)

### Community 10 - "_has_keys"
Cohesion: 0.20
Nodes (5): _has_keys(), _insert(), _is_trivia(), _section_start(), _table_name()

### Community 11 - "test_layout.py"
Cohesion: 0.23
Nodes (8): render(), test_minor_version(), test_module_name(), test_package_name_falls_back_to_directory(), test_package_name_prefers_project_name(), test_read_pyproject_reports_invalid_toml(), test_read_text_treats_missing_as_empty(), test_render_fills_every_placeholder()

### Community 12 - "test_ruff_config.py"
Cohesion: 0.10
Nodes (14): drop_pyright_venv(), drop_redundant_ruff_settings(), check_ruff_redundancy(), load_shared(), Redundancy, redundant_settings(), repo_wide_ignores(), parse() (+6 more)

### Community 13 - "split_sections"
Cohesion: 0.12
Nodes (9): _edit_section(), join_sections(), remove_tables(), rename_key(), _replace_keeping_spacing(), Section, split_sections(), table_names() (+1 more)

### Community 14 - "test_line_merge.py"
Cohesion: 0.24
Nodes (9): merge(), missing_entries(), _rules(), template_rules(), test_gitattributes_marks_graphify_output_as_generated(), test_merge_appends_only_missing_rules(), test_merge_creates_file_when_absent(), test_merge_leaves_complete_file_alone() (+1 more)

### Community 15 - "remove_array_items"
Cohesion: 0.09
Nodes (10): use_hatchling(), _code_part(), _key_lines(), remove_array_items(), remove_key(), section_text(), _value_end(), _without_items() (+2 more)

### Community 16 - "lookup"
Cohesion: 0.16
Nodes (7): check_build(), check_ruff(), tox_departures(), module_name(), lookup(), lookup_list(), lookup_table()

### Community 17 - "add_lines"
Cohesion: 0.11
Nodes (7): _add_per_file_ignores(), configure_ruff(), add_lines(), append_table(), replace_table(), TestConfigureRuff, TestEditing

### Community 18 - "merge_dependency_groups"
Cohesion: 0.22
Nodes (4): add_missing_tables(), merge_dependency_groups(), TestAddMissingTables, TestMergeDependencyGroups

### Community 19 - "test_templates.py"
Cohesion: 0.23
Nodes (11): minimum(), test_minimum_does_not_install_from_the_lock(), test_minimum_installs_nothing_before_its_own_resolution(), test_minimum_resolves_package_and_tests_in_one_step(), test_minimum_runs_by_default(), test_minimum_uses_the_oldest_supported_python(), test_no_env_replaces_the_coverage_setting(), test_other_test_envs_use_the_lock() (+3 more)

### Community 20 - "default.json"
Cohesion: 0.11
Nodes (17): config:recommended, description, extends, lockFileMaintenance, automerge, description, enabled, schedule (+9 more)

### Community 21 - "hooks"
Cohesion: 0.18
Nodes (10): entry, id, language, name, pass_filenames, types, types_or, repos (+2 more)

### Community 22 - "/dev-standards-comply"
Cohesion: 0.20
Nodes (9): 1. Preflight, 2. Update the submodule and find the delta, 3. Classify the standards, 4. Audit, 5. Decide what to change, 6. Apply, 7. Verify, 8. Report (+1 more)

### Community 24 - "renovate.json"
Cohesion: 0.40
Nodes (4): extends, github>markjamie/dev-standards//renovate/default, packageRules, $schema

### Community 25 - "templates/renovate.json"
Cohesion: 0.50
Nodes (3): extends, github>markjamie/dev-standards//renovate/default, $schema

### Community 30 - "test_toml_text.py"
Cohesion: 0.20
Nodes (4): toml_key(), toml_value(), TestLookup, TestWriting

## Knowledge Gaps
- **4 isolated node(s):** `dev-standards`, `github>markjamie/dev-standards//renovate/default`, `config:recommended`, `github>markjamie/dev-standards//renovate/default`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 227 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BootstrapError` connect `test_cli.py` to `test_ci.py`, `test_apply.py`, `apply.py`, `test_layout.py`, `remove_array_items`, `read_pyproject`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `BootstrapError` (e.g. with `main()` and `TestUpdatePyproject`) actually correct?**
  _`BootstrapError` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `dev-standards`, `github>markjamie/dev-standards//renovate/default`, `config:recommended` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_cli.py` be split into smaller, more focused modules?**
  _Cohesion score 0.055501460564751706 - nodes in this community are weakly interconnected._
- **Why does `apply_templates()` connect `test_apply.py` to `test_cli.py`, `test_ci.py`, `gaps`, `apply.py`, `test_line_merge.py`, `read_pyproject`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `test_ci.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08846153846153847 - nodes in this community are weakly interconnected._
- **Why does `lookup()` connect `lookup` to `test_ci.py`, `checks.py`, `apply.py`, `test_ruff_config.py`, `remove_array_items`, `add_lines`, `merge_dependency_groups`, `read_pyproject`, `test_toml_text.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._