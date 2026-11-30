![docstr-health logo](assets/logo.png)

**Health score and visualization for Python docstrings.**

`docstr-health` analyzes the quality of docstrings across any Python project —
locally, from a Git repository, or straight from a PyPI package — and renders a
color-coded report in the terminal.

![docstr-health preview](assets/preview.gif)

## Why docstr-health?

- **Local & remote scanning** — local directories, Git repositories and PyPI packages.
- **Quality grading** — every function gets a status: `bad`, `good`, `special`, `epic`.
- **Rich terminal UI** — panels, tables and progress bars powered by [Rich](https://github.com/Textualize/rich).
- **Configurable rules** — symbols, colors and keyword levels via `config.toml`.
- **PEP 257 awareness** — detects `Args`, `Returns`, `Raises` and other sections.
- **CI friendly** — a quiet `--ci` mode with a configurable failure threshold.

## Installation

=== "pip"

    ```shell
    pip install docstr-health
    ```

=== "uv"

    ```shell
    uv tool install docstr-health
    ```

## Quick start

```shell
docstr-health /path/to/project
```

If no path is given, the current directory is scanned.


## What's Next?

<div class="grid cards" markdown>

-   :material-download:{ .lg .middle } **[Installation](getting-started/installation.md)**

    ---

    Install docstr-health with pip or uv

-   :material-lightning-bolt:{ .lg .middle } **[Quick Start](getting-started/quick-start.md)**

    ---

    Your first scan in under a minute

-   :material-console:{ .lg .middle } **[Usage Guide](usage/basic.md)**

    ---

    Local, Git, and PyPI scanning modes

-   :material-api:{ .lg .middle } **[API Reference](api/overview.md)**

    ---

    Explore the internal modules

</div>