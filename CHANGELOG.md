# Changelog

## [Unreleased]

## [0.1.0] — 2026-05-20

Initial open-source release.

### Added

**Core**
- **12 data science skills** — loading, profiling, cleaning, validation, exploration, transformation, synthesis, statistical analysis, visualization, reporting, lifecycle orchestration, workspace init
- **13 slash commands** — `commands/magic/` (connect, deliver, explore, lifecycle, status, etc.)
- **CLI installer** — `npx @votee-ai/magic-data-agent-skills init --tools claude,cursor` supports 30 AI tools
- **2 installation paths** — CLI installer and Vercel Skills CLI (`npx skills add`)

**Scripts**
- `text_parser.py` — parse semi-structured text fields (tag-value, key-value, delimited templates) into structured CSV columns
- `detect_all_issues.py` — meta-profiler combining quality, distribution, outlier, and correlation analysis into a single JSON report
- `content_validator.py` — three-layer content validation: sentinel/placeholder detection, length anomaly detection, column uniformity
- `validate_statistics.py` — recompute descriptive statistics and compare against a reported stats JSON
- `validate_chart.py` — verify chart output file existence and format conformance
- `validate_report.py` — check generated reports for required sections and non-empty content
- `prepare_for_exploration.py` — enrich CSV with numeric representations of text columns

**Flags**
- `--auto-checkpoint` on `execute_cleaning_plan.py`, `validate_schema.py`, `descriptive_stats.py`, `hypothesis_test.py` — saves numbered checkpoint copies on success
- `--explain` on `execute_cleaning_plan.py`, `validate_schema.py`, `descriptive_stats.py`, `hypothesis_test.py`, `merge_datasets.py`, `aggregate.py`, `derive_columns.py` — prints a JSON execution plan without writing files

**Format support**
- JSONL (`.jsonl` / `.ndjson`) input support across loading, validation, and transformation scripts
- `--flatten-depth` option on `load_file.py` for nested JSONL field flattening

**Enhancements**
- `chart_selector.py` returns a numeric `score` field (0–100) per recommendation, sorted by score
- `infer_schema.py` and `validate_schema.py` emit `type_inference_warnings` for dtype mismatches
- Fuzzy column name suggestions in error messages (via `rapidfuzz`, if installed)
- Transformation scripts write output in format-aware mode based on file extension

**Governance**
- Apache 2.0 license, CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, NOTICE
- GitHub Actions CI workflow, issue templates, PR template

### Fixed
- `content_validator.py` — `is_cjk_dominant()` crash on pandas Series input
- `prepare_for_exploration.py` — returns exit code 0 on `success: false`
- `magic-data-lifecycle/SKILL.md` — backtick-quoted `pipeline.py` picked up by test regex

### Removed
- 21 stale test files (imported from deleted `_magic_shared/` utility layer)

## Getting Started

After installing, try these features:

1. Add `--explain` to any supported script to preview what it will do without writing files.
2. Add `--auto-checkpoint` to pipeline scripts for automatic versioned snapshots.
3. Use `detect_all_issues.py` instead of running quality/distribution/outlier/correlation scripts individually.
4. Use `text_parser.py` to structure free-text fields before analysis.
5. Use `content_validator.py` to scan for placeholder/sentinel values before analysis.

**Optional dependency:**
```bash
pip install "rapidfuzz>=3.0.0,<4.0.0"  # improves error messages with fuzzy column suggestions
```
