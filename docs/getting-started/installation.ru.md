# Установка

## Требования

- [Python](https://www.python.org/) **3.11 или новее** (CPython)
- [Git](https://git-scm.com/) — нужен только для сканирования удалённых Git-репозиториев

Единственная зависимость времени выполнения — [Rich](https://github.com/Textualize/rich),
устанавливается автоматически.

## Через pip

```shell
pip install docstr-health
```

## Через uv

Установка как глобального инструмента:

```shell
uv tool install docstr-health
```

Или разовый запуск без установки:

```shell
uvx docstr-health /path/to/project
```

## Из исходников

```shell
git clone https://github.com/PurpleSwtr/docstr-health.git
cd docstr-health

uv venv
uv sync
```

Затем запускайте CLI через uv:

```shell
uv run docstr-health --version
```

## Проверка установки

```shell
docstr-health --version
```

## Что дальше

- [Быстрый старт](quick-start.md) — запустите первое сканирование.
- [Конфигурация](../usage/configuration.md) — настройте правила под свой проект.
