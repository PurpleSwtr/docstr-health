# Продвинутые возможности

## Компактный режим

Скрыть панели по модулям и показать только таблицы статистики:

```shell
docstr-health --compact
```

Полезно в CI или когда важна только агрегированная оценка.

## Учёт docstring'ов модулей

По умолчанию проверяются только функции, методы и классы. Добавить в анализ
собственный `__doc__` модуля можно так:

```shell
docstr-health --doc-modules
```

## Игнорирование тестов

Пропустить тестовые файлы и директории:

```shell
docstr-health --ignore-tests
```

Это добавляет `test_` в шаблоны исключений для текущего запуска.

## Короткие имена

Показывать только имя файла модуля вместо полного пути:

```shell
docstr-health --short-names
```

## Кэширование удалённых источников

Удалённые Git-репозитории и пакеты PyPI кэшируются в
`~/.cache/docstr-health/repos/`, чтобы повторные запуски были быстрыми.

- `--cache-dir PATH` — использовать собственное место для кэша.
- `--no-cache` — всегда загружать свежую копию и удалять её после работы.

```shell
docstr-health --repo-url https://github.com/user/repo.git --cache-dir /tmp/cache
docstr-health --pypi-package requests --no-cache
```

## Отладочное логирование

Установите `debug = true` в `[tool.docstr-health]` (или в поставляемом
`config.toml`), чтобы писать подробные логи в
`~/.cache/docstr-health/logs/app.log`.

## Комбинирование опций

Флаги свободно сочетаются:

```shell
docstr-health ./src \
  --compact \
  --doc-modules \
  --ignore-tests \
  --short-names \
  --threshold-special 40
```
