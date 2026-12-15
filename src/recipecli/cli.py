
"""Логика запуска CLI и обработки файлов."""

import logging
from pathlib import Path

from .factories import (
    create_slicer,
    create_marinator,
    create_heater,
)


def setup_logging():
    """Настраивает запись логов в файл."""
    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    handler = logging.FileHandler(
        log_path,
        mode="a",
        encoding="utf-8"
    )

    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[handler],
        force=True
    )


def run_application(args):
    """Выполняет обработку ингредиентов и сохраняет результат."""
    setup_logging()

    input_path = Path(args.input)
    output_path = Path(args.output)

    logging.info("Запуск приложения Recipe CLI.")
    logging.info(
        "Аргументы: input=%s, output=%s, mode=%s",
        input_path, output_path, args.mode
    )

    # Чтение входного файла
    try:
        if input_path.is_dir():
            print(f"Ошибка: указан путь к папке — {input_path}")
            logging.error("Вместо файла указана папка.")
            return 1

        if input_path.suffix.lower() != ".txt":
            print("Ошибка: поддерживаются только TXT-файлы.")
            logging.error("Неподдерживаемый формат входного файла.")
            return 3

        with input_path.open("r", encoding="utf-8") as file:
            lines = file.readlines()

        if lines:
            lines[0] = lines[0].lstrip("\ufeff")

    except FileNotFoundError:
        print(f"Ошибка: файл не найден — {input_path}")
        logging.error("Входной файл не найден.")
        return 1

    except PermissionError:
        print(f"Ошибка: нет доступа к файлу — {input_path}")
        logging.error("Нет доступа для чтения входного файла.")
        return 1

    except UnicodeDecodeError:
        print("Ошибка: файл содержит некорректный текст.")
        logging.error("Ошибка кодировки входного файла.")
        return 3

    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        logging.error("Ошибка чтения: %s", error)
        return 1

    # Проверка содержимого
    ingredients = []

    for line_number, line in enumerate(lines, start=1):
        ingredient = line.strip()

        if not ingredient:
            continue

        if "," in ingredient or ";" in ingredient:
            print(
                f"Ошибка формата: строка {line_number} "
                "должна содержать один ингредиент."
            )
            logging.error("Некорректная строка %s.", line_number)
            return 3

        ingredients.append(ingredient)

    logging.info("Входной файл загружен.")
    logging.info("Количество ингредиентов: %s", len(ingredients))

    if not ingredients:
        print("Предупреждение: входной файл пустой.")
        logging.warning("Входной файл пустой.")

    # Выбор операции
    logging.info("Выбран режим обработки: %s", args.mode)

    if args.mode == "slice":
        thickness = int(args.thickness) if args.thickness.is_integer() else args.thickness
        operation = create_slicer(thickness)

    elif args.mode == "marinate":
        operation = create_marinator(args.sauce)

    else:
        operation = create_heater(args.temperature)

    result = operation(ingredients)

    # Подробный вывод
    if args.verbose:
        print("Подробный режим включён.")
        print("Исходные ингредиенты:", ingredients)
        print("Выбранный режим:", args.mode)
        print("Количество ингредиентов:", len(ingredients))
        print("Результат обработки:", result)
    else:
        print("Результат обработки:", result)

    logging.info("Обработка ингредиентов завершена.")

    # Сохранение результата
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("w", encoding="utf-8") as file:
            for ingredient in result:
                file.write(ingredient + "\n")

        print(f"Результат сохранён в файл: {output_path}")
        logging.info("Результат сохранён: %s", output_path)
        logging.info("Работа приложения завершена.")

        return 0

    except PermissionError:
        print(f"Ошибка: нет доступа для записи — {output_path}")
        logging.error("Нет доступа для записи результата.")
        return 2

    except OSError as error:
        print(f"Ошибка сохранения файла: {error}")
        logging.error("Ошибка сохранения: %s", error)
        return 2
