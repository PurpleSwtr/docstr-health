# Installation

## Requirements

- [Python](https://www.python.org/) **3.11 or newer** (CPython)
- [Git](https://git-scm.com/) — only required for scanning remote Git repositories

The only runtime dependency is [Rich](https://github.com/Textualize/rich), which is
installed automatically.

## Using pip

```shell
pip install docstr-health
```

## Using uv

Install as a globally available tool:

```shell
uv tool install docstr-health
```

Or run it ad-hoc without installing:

```shell
uvx docstr-health /path/to/project
```

## From source

```shell
git clone https://github.com/PurpleSwtr/docstr-health.git
cd docstr-health

uv venv
uv sync
```

Then run the CLI through uv:

```shell
uv run docstr-health --version
```

## Verify the installation

```shell
docstr-health --version
```

## Next steps

- [Quick Start](quick-start.md) — run your first scan.
- [Configuration](../usage/configuration.md) — tailor rules to your project.
