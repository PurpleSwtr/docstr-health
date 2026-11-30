![Лого docstr-health](assets/logo.png)

**Оценка здоровья и визуализация документации Python.**

`docstr-health` анализирует качество docstring'ов в любом Python-проекте —
локально, из Git-репозитория или напрямую из пакета PyPI — и выводит
цветной отчёт в терминале.

![Превью docstr-health](assets/preview.gif)

## Почему docstr-health?

- **Локальное и удалённое сканирование** — локальные директории, Git-репозитории и пакеты PyPI.
- **Оценка качества** — каждый объект получает статус: `bad`, `good`, `special`, `epic`.
- **Богатый терминальный интерфейс** — панели, таблицы и прогресс-бары на базе [Rich](https://github.com/Textualize/rich).
- **Настраиваемые правила** — символы, цвета и уровни ключевых слов через `config.toml`.
- **Учёт PEP 257** — распознаются секции `Args`, `Returns`, `Raises` и другие.
- **Дружелюбен к CI** — тихий режим `--ci` с настраиваемым порогом неудачи.

## Установка

=== "pip"

    ```shell
    pip install docstr-health
    ```

=== "uv"

    ```shell
    uv tool install docstr-health
    ```

## Быстрый старт

```shell
docstr-health /path/to/project
```

Если путь не указан, сканируется текущая директория.

## Что дальше?

<div class="grid cards" markdown>

-   :material-download:{ .lg .middle } **[Установка](getting-started/installation.md)**

    ---

    Установите docstr-health через pip или uv

-   :material-lightning-bolt:{ .lg .middle } **[Быстрый старт](getting-started/quick-start.md)**

    ---

    Первое сканирование меньше чем за минуту

-   :material-console:{ .lg .middle } **[Руководство](usage/basic.md)**

    ---

    Локальный, Git- и PyPI-режимы сканирования

-   :material-api:{ .lg .middle } **[Справочник API](api/overview.md)**

    ---

    Познакомьтесь с внутренними модулями

</div>
