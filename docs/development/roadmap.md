# Roadmap

The planned evolution of `docstr-health`, grouped by milestone.

## v0.1.0 — Testing & Docstrings

- Test suite setup
- Testing on different Python versions
- Docstring unification

## v0.2.0 — Statistics & Reporting

- Percentage metrics (docstring presence, status breakdown)
- Per-module and project overall score/rating
- JSON and Markdown export (`--output json|md`)
- Average, median, longest docstring stats

## v0.3.0 — Rich Display & Checkers

- Tree view with `rich.Tree` (modules → classes → functions)
- Visual distinction of classes vs functions
- Type annotation checker (per-function args/return state)
- Test coverage checker
- Project structure checker (README, `pyproject.toml`, `.gitignore`)

## v0.4.0 — CLI Expansion

- `--function`, `--module`, `--from-file` flags
- Private/dunder methods inclusion flag
- `@staticmethod` detection suggestion
- Custom parser error output
- Skipped modules in the statistics table with color

## v1.0.0 — Production Ready

- Pre-commit hook
- Exit codes for CI integration
- Performance optimization (memory usage)
- Comprehensive documentation (mkdocs)
- `SECURITY.md`, `CITATION.cff`
- PEP 257 / PEP 263 audit

See the source of truth in
[ROADMAP.md](https://github.com/PurpleSwtr/docstr-health/blob/main/ROADMAP.md).
