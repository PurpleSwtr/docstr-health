# Quick Start

This page walks you through the most common `docstr-health` commands.

## Scan a local project

```shell
docstr-health /path/to/project
```

If you omit the path, the current directory is scanned:

```shell
docstr-health
```

## Scan a Git repository

```shell
docstr-health --repo-url https://github.com/user/repo.git
```

The repository is cloned into a cache directory (shallow clone) and scanned
automatically. Subsequent runs reuse the cache.

## Scan a PyPI package

```shell
docstr-health --pypi-package requests
```

The package is downloaded and scanned without affecting your environment.

## Get a summary only

Hide the per-module panels and print only the statistics tables:

```shell
docstr-health --compact
```

## Use it in CI

```shell
docstr-health --ci --repo-url https://github.com/user/repo.git
```

In CI mode the terminal output is suppressed and the process exits with a
non-zero code when the project status falls below the configured failure level.

---

See [Basic Usage](../usage/basic.md) for a deeper look at every scanning mode, and
[Thresholds & CI Mode](../usage/thresholds.md) to learn how statuses are computed.
