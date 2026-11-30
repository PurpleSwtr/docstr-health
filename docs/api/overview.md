# API Reference

`docstr-health` is organized into a small set of focused packages. This section is
generated automatically from the source with [mkdocstrings](https://mkdocstrings.github.io/).

## Package layout

```text
docstr_health/
├── main.py          # CLI entry point
├── config.toml      # Default configuration
├── cli/             # Argument parsing and Rich rendering
├── checkers/        # Docstring / project analysis
├── core/            # Config, enums, exceptions, logging
├── models/          # AST-backed data models
└── sources/         # Local, Git and PyPI source providers
```

## Modules

| Section                    | Covers                                    |
| -------------------------- | ----------------------------------------- |
| [CLI](cli.md)              | Parser, runner, Rich output, progress bar |
| [Checkers](checkers.md)    | Docstring grading and project orchestration |
| [Core](core.md)            | Configuration, enums, exceptions, logging |
| [Models](models.md)        | `PythonModule`, `PythonFunction`, reports |
| [Sources](sources.md)      | Local, Git, and PyPI providers            |

## Entry point

::: docstr_health.main
    options:
      show_root_heading: true
