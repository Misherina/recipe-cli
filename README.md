# Recipe CLI

Консольная утилита для обработки списка ингредиентов. Проект переносит четыре задания лабораторной работы № 8 в модульный Python-пакет и предоставляет интерфейс командной строки.

## 1. Вариант и предметная область

- Лабораторная работа: № 10.
- Вариант: 13 (Closure_3).
- Предметная область: ингредиенты и рецепты.
- Тип входных данных: `list[str]`.

## 2. Формат входных данных

Используется TXT: каждый ингредиент записывается отдельной строкой. Это соответствует плоскому списку строк (`list[str]`) и не требует хранения дополнительных полей. Пустые строки игнорируются.

Пример `data/input.txt`:

```text
tomato
potato
carrot
onion
```

## 3. Структура проекта

```text
recipe-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── main.py
├── data/
│   ├── input.txt
│   ├── empty.txt
│   └── invalid.txt
├── src/
│   └── recipecli/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       ├── pipeline/
│       │   ├── __init__.py
│       │   └── processor.py
│       └── cli.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_cli.py
└── examples/
    └── example_ingredients.txt
```

## 4. Требования к Python и установка

Для запуска проекта необходимы:

- Python версии 3.10 или выше.
- Операционная система Windows, Linux или macOS.


2. Скачивание проекта

1. Открыть репозиторий: https://github.com/Misherina/recipe-cli
2. Нажать зелёную кнопку Code.
3. Выбрать Download ZIP.
4. Распаковать скачанный архив в удобную папку.

3. Открытие папки проекта

Открыть терминал (PowerShell или CMD) в распакованной папке "recipe-cli".

4. Создание виртуального окружения

Выполнить команду:

```bash
python -m venv .venv
```

5. Активация виртуального окружения

Windows (CMD):

```bash
.venv\Scripts\activate.bat
```

Windows (PowerShell):

```bash
.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

6. Установка проекта

```bash
python -m pip install -e .
```

7. Проверка установки

Посмотреть доступные параметры:

```bash
python main.py --help
```

8. Запуск программы

Обработка ингредиентов:

```bash
python main.py -i data/input.txt -m process --thickness 3
```

Анализ ингредиентов:

```bash
python main.py -i data/input.txt -m analyze --sauce pesto
```

Получение статистики:

```bash
python main.py -i data/input.txt -m stats
```

9. Запуск автоматических тестов

```bash
python -m unittest discover tests -v
```

При успешном выполнении в конце появится сообщение "OK".

10. Завершение работы

Для выхода из виртуального окружения выполнить:

deactivate

Примечание

Входные данные находятся в папке "data/". Для запуска программы используется файл "data/input.txt".

Результаты обработки сохраняются в выходной файл, указанный параметром "--output" или используемый по умолчанию.
Также приложение можно запускать из корня проекта напрямую: `main.py` добавляет каталог `src` в путь импорта.

## 5. Режимы работы

| Режим | Назначение | Используемые компоненты ЛР 8 |
|---|---|---|
| `process` | Последовательно применяет выбранные преобразователи через конвейер | фабрики и `CookingPipeline` |
| `analyze` | Применяет операции через анализатор, показывает историю и количество элементов | `Recipe` |
| `stats` | Показывает статистику списка ингредиентов | анализ данных |

В режиме `stats` выводятся количество ингредиентов, количество уникальных названий, минимальная, максимальная и средняя длина названия.

## 6. Аргументы командной строки

| Аргумент | Тип | Обязательный | По умолчанию | Назначение |
|---|---|---:|---|---|
| `-i`, `--input` | `str` | Да | — | Входной TXT-файл |
| `-o`, `--output` | `str` | Нет | `data/output.txt` | Выходной файл |
| `-m`, `--mode` | `choices` | Нет | `process` | `process`, `analyze` или `stats` |
| `-v`, `--verbose` | флаг | Нет | `False` | Подробный вывод и логирование шагов |
| `--thickness` | `float` | Нет | `None` | Толщина нарезки в мм |
| `--sauce` | `str` | Нет | `None` | Соус для маринования |
| `--temperature` | `int` | Нет | `None` | Температура нагрева в °C |

Специфичные параметры соответствуют параметрам фабрик Closure_3. Если параметр не передан, соответствующая фабрика не добавляется в конвейер. Если не передан ни один параметр, данные возвращаются без изменений с предупреждением.

## 7. Примеры запуска

```bash
# Справка
python main.py --help

# Нарезка
python main.py -i data/input.txt -m process --thickness 3

# Маринование и нагрев в одном конвейере
python main.py -i data/input.txt -m process --sauce pesto --temperature 200 -v

# Анализатор с историей операций
python main.py -i data/input.txt -m analyze --thickness 2

# Статистика
python main.py -i data/input.txt -m stats
```

Результат режимов `process` и `analyze` по умолчанию записывается в `data/output.txt`. Путь можно изменить через `-o`.

## 8. Обработка ошибок и коды завершения

| Ситуация | Код |
|---|---:|
| Успешная работа, в том числе пустой файл | `0` |
| Входной файл отсутствует, указан каталог или нет прав на чтение | `1` |
| Нет прав на запись или ошибка сохранения | `2` |
| Неподдерживаемый формат или некорректное содержимое | `3` |

Пустой файл вызывает предупреждение, но не считается ошибкой. При сохранении отсутствующие родительские каталоги создаются автоматически через `Path.mkdir(parents=True, exist_ok=True)`. Чтение и запись выполняются в UTF-8. Ошибки выводятся понятным сообщением без traceback.

Подробный отчёт с проверочными командами и ожидаемыми кодами выхода: [`docs/negative-scenarios-report.md`](docs/negative-scenarios-report.md).

## 9. Тестирование

Установите проект в editable-режиме, затем выполните:

```bash
python -m unittest discover tests -v
```

Тесты разделены по фабрикам, декораторам, анализатору, конвейеру и CLI. Они проверяют преобразования, историю операций, статистику, файловые сценарии и коды выхода.

## 10. Логирование, автор и репозиторий

Журнал дописывается в `data/app.log` в формате:

```text
[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение
```

Логируются запуск и версия, аргументы, загрузка и объём данных, операции, результат сохранения и ошибки. Файл журнала исключён из Git.

- Автор: Пепеляева Марина
- Группа: ИТ-8
- GitHub: https://github.com/Misherina/recipe-clia/recipe-cli

## Проверки перед сдачей

```bash
python -m unittest discover tests -v
python main.py -i data/input.txt -m process --thickness 3
python main.py -i data/input.txt -m analyze --sauce pesto
python main.py -i data/input.txt -m stats
git status --short
git log --graph --oneline --all
```
