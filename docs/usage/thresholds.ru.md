# Пороги и режим CI

## Пороги

Сопоставление статусов отдельных функций и общего статуса модуля управляется
четырьмя процентными порогами:

| Опция                | По умолч. | Значение                                              |
| -------------------- | :-------: | ----------------------------------------------------- |
| `threshold_bad`      |   `80`    | Выше этой доли `bad` → модуль получает `bad`.         |
| `threshold_warning`  |   `60`    | Выше этой доли `bad` → модуль получает `warning`.     |
| `threshold_special`  |   `50`    | Выше этой доли `special` → модуль получает `special`. |
| `threshold_epic`     |   `50`    | Выше этой доли `epic` → модуль получает `epic`.       |

Переопределить их можно из командной строки:

```shell
docstr-health --threshold-bad 70 --threshold-warning 50
```

Или в `pyproject.toml`:

```toml
[tool.docstr-health]
threshold_bad = 70
threshold_warning = 50
threshold_special = 60
threshold_epic = 40
```

## Режим CI

Включите режим CI флагом `--ci` (или `ci = true` в конфиге):

```shell
docstr-health --ci /path/to/project
```

В режиме CI:

- Весь вывод в терминал подавляется — удобно в пайплайнах.
- Процесс завершается с кодом `1`, когда статус проекта равен заданному
  `failure_level` или ниже.

Уровень неудачи задаётся опцией `failure_level` (по умолчанию `warning`):

```toml
[tool.docstr-health]
ci = true
failure_level = "good"
```

Статусы упорядочены как `bad < warning < good < special < epic`, поэтому
`failure_level = "good"` завалит сборку, если проект не достиг хотя бы `special`.

## Коды выхода

| Код  | Значение                                                     |
| ---- | ------------------------------------------------------------ |
| `0`  | Успех.                                                       |
| `1`  | Ошибка CI или невосстановимая ошибка `DocstrHealthError`.    |

## Пример шага GitHub Actions

```yaml
- name: Check docstring health
  run: |
    pip install docstr-health
    docstr-health --ci --threshold-warning 50
```
