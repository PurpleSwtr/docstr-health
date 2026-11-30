# Конфигурация

`docstr-health` поставляется с разумными настройками по умолчанию, которые
хранятся в `config.toml` внутри пакета. Любую из них можно переопределить в
`pyproject.toml` вашего проекта в секции `[tool.docstr-health]`.

## Переопределение в pyproject.toml

```toml
[tool.docstr-health]
excluded = [".venv", "__init__", "__pycache__", "migrations"]
excluded_functions = ["wrapper", "main"]
threshold_bad = 80
threshold_warning = 60
threshold_special = 50
threshold_epic = 50
ci = false
failure_level = "warning"
```

Значения из `pyproject.toml` имеют приоритет над настройками пакета.

## Доступные опции

### Сканирование

| Опция                | Тип        | По умолчанию                               | Описание                                       |
| -------------------- | ---------- | ------------------------------------------ | ---------------------------------------------- |
| `excluded`           | `string[]` | `.venv`, `venv`, `__init__`, `__pycache__` | Фрагменты имён, исключаемых из сканирования.   |
| `excluded_functions` | `string[]` | `wrapper`                                  | Имена функций, игнорируемых при проверке.      |
| `use_uv`             | `bool`     | `true`                                     | Предпочитать `uv` вместо `pip` при загрузке PyPI.|
| `debug`              | `bool`     | `false`                                    | Включить отладочный лог в файл.                |

### Статусы и пороги

| Опция                | Тип   | По умолч. | Описание                                             |
| -------------------- | ----- | --------- | ---------------------------------------------------- |
| `threshold_bad`      | `int` | `80`      | Доля `bad`, выше которой модуль получает `bad`.      |
| `threshold_warning`  | `int` | `60`      | Доля `bad`, выше которой модуль получает `warning`.  |
| `threshold_special`  | `int` | `50`      | Доля `special` для статуса `special`.                |
| `threshold_epic`     | `int` | `50`      | Доля `epic` для статуса `epic`.                      |

### CI

| Опция           | Тип    | По умолч.   | Описание                                        |
| --------------- | ------ | ----------- | ----------------------------------------------- |
| `ci`            | `bool` | `false`     | Включить тихий режим CI.                        |
| `failure_level` | `str`  | `"warning"` | Статус, при котором CI завершается с ошибкой.   |

### Внешний вид

Символы и цвета для каждого статуса настраиваются:

```toml
[tool.docstr-health]
bad_symbol = "✗"
bad_color = "red"
good_symbol = "✔"
good_color = "green"
special_symbol = "★"
special_color = "yellow"
epic_symbol = "♥"
epic_color = "purple"
```

!!! tip
    Полный список ключей, включая варианты `common_*`, `warning_*` и `skipped_*`,
    доступен в поставляемом `config.toml`.

## Уровни ключевых слов

Статус docstring также зависит от того, какие ключевые слова он содержит. Эти
наборы задаются для каждого уровня требований (`requires_v1` … `requires_v4`), а
по умолчанию используется самый полный уровень (`requires_v4`):

- ключевые слова **special**: `Args:`, `Parameters:`, `Attributes:`, `:param`,
  `:type` и их варианты.
- ключевые слова **epic**: `Raises:`, `Usage:`, `Examples:`, `:raises` и их
  варианты.

## Где хранятся файлы

Кэш и логи находятся в домашней директории:

```text
~/.cache/docstr-health/
├── repos/    # кэш Git-клонов и загруженных пакетов
└── logs/     # ротируемые лог-файлы (app.log)
```

Используйте `--cache-dir`, чтобы разместить кэш в другом месте.
