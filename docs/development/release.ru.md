# Процесс релиза

Эта страница описывает, как готовится и публикуется новая версия `docstr-health`.

## Версионирование

Проект следует [семантическому версионированию](https://semver.org/). Текущая
версия задаётся в `pyproject.toml`:

```toml
[project]
name = "docstr-health"
version = "0.1.5"
```

## Шаги

### 1. Создайте ветку релиза

Ответвитесь от `dev`:

```shell
git checkout dev
git pull origin dev
git checkout -b release/x.y.z
```

### 2. Обновите версию

Измените `version` в `pyproject.toml`.

### 3. Обновите changelog

Перенесите невыпущенные записи в новую секцию в
[CHANGELOG.md](https://github.com/PurpleSwtr/docstr-health/blob/main/CHANGELOG.md):

```markdown
## [x.y.z] - YYYY-MM-DD

### Features
- …

### Bug Fixes
- …
```

### 4. Проверьте

```shell
uv run ruff check .
uv run mypy docstr_health
uv run pytest
```

### 5. Смёрджите в `dev`, затем в `main`

Откройте PR из `release/x.y.z` в `dev`, затем, когда всё зелёное, смёрджите `dev`
в `main`.

### 6. Поставьте тег

```shell
git tag -a vx.y.z -m "Release x.y.z"
git push origin vx.y.z
```

### 7. Соберите и опубликуйте

```shell
uv build
uv publish
```

Пакеты (sdist и wheel) загружаются в
[PyPI](https://pypi.org/project/docstr-health/).

### 8. Смёрджите обратно

Смёрджите `main` обратно в `dev`, чтобы ветки оставались синхронными.
