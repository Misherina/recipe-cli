"""Командный интерфейс приложения Recipe CLI."""

import argparse
import logging
from pathlib import Path

from .factories import (
    create_slicer,
    create_marinator,
    create_heater,
)
from .pipeline import CookingPipeline


def positive_float(value):
    """Проверяет, что число положительное."""
    try:
        number = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Значение должно быть числом."
        ) from error

    if number <= 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть больше нуля."
        )
    return number


def positive_int(value):
    """Проверяет, что целое число положительное."""
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Значение должно быть целым числом."
        ) from error

    if number <= 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть больше нуля."
        )
    return number


def parse_args():
    """Создаёт и разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="CLI-утилита для обработки ингредиентов.",
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/ingredients.txt -m slice\n"
            "  python main.py -i data/ingredients.txt -m slice --thickness 3\n"
            "  python main.py -i data/ingredients.txt -m heat --temperature 200\n"
            "  python main.py -i data/ingredients.txt -m marinate --sauce pesto -v"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к входному TXT-файлу с ингредиентами.",
    )
    parser.add_argument(
        "-o", "--output",
        default="output/result.txt",
        help="Путь для сохранения результата.",
    )
    parser.add_argument(
        "-m", "--mode",
        choices=["slice", "marinate", "heat"],
        default="slice",
        help="Режим обработки: slice, marinate или heat.",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод.",
    )
    parser.add_argument(
        "--thickness",
        type=positive_float,
        default=5.0,
        help="Толщина нарезки в мм (по умолчанию: 5).",
    )
    parser.add_argument(
        "--temperature",
        type=positive_int,
        default=180,
        help="Температура нагрева в градусах C (по умолчанию: 180).",
    )
    parser.add_argument(
        "--sauce",
        default="tomato_sauce",
        help="Название соуса для маринования.",
    )
    return parser.parse_args()


def configure_logging():
    """Настраивает запись журнала в UTF-8."""
    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_path,
        filemode="a",
        encoding="utf-8",
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,
    )


def run_application(args):
    """Выполняет обработку ингредиентов и возвращает код выхода.

    Аргументы командной строки разбираются в main.py и передаются сюда.
    """
    configure_logging()

    input_path = Path(args.input)
    output_path = Path(args.output)

    logging.info("Запуск приложения Recipe CLI.")
    logging.info(
        "Аргументы: input=%s, output=%s, mode=%s",
        input_path,
        output_path,
        args.mode,
    )

    if args.verbose:
        print("Подробный режим включён.")
        logging.info("Включён подробный режим.")

    # Проверка и чтение входного файла.
    logging.info("Начата проверка входного файла: %s", input_path)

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

        logging.info("Входной файл успешно прочитан.")

    except FileNotFoundError:
        print(f"Ошибка: файл не найден — {input_path}")
        logging.error("Входной файл не найден.")
        return 1
    except PermissionError:
        print(f"Ошибка: нет доступа к файлу — {input_path}")
        logging.error("Нет доступа для чтения входного файла.")
        return 1
    except OSError as error:
        print(f"Ошибка чтения файла: {error}")
        logging.exception("Ошибка при чтении входного файла.")
        return 1

    # Подготовка списка ингредиентов.
    ingredients = [
        line.strip()
        for line in lines
        if line.strip()
    ]

    if not ingredients:
        print("Предупреждение: входной файл пуст.")
        logging.warning("Входной файл пуст.")
        logging.info("Работа приложения завершена.")
        return 0

    # Проверка содержимого.
    logging.info("Начата проверка содержимого файла.")
    if any("," in item or ";" in item for item in ingredients):
        print(
            "Ошибка: указывайте каждый ингредиент "
            "с новой строки без запятых и точек с запятой."
        )
        logging.error("Обнаружен некорректный формат ингредиентов.")
        return 3

    logging.info(
        "Проверка содержимого завершена. Количество ингредиентов: %s",
        len(ingredients),
    )

    print("Исходные ингредиенты:", ingredients)
    if args.verbose:
        print("Выбранный режим:", args.mode)
        print("Количество ингредиентов:", len(ingredients))

    logging.info("Выбран режим обработки: %s", args.mode)

    # Создание операции обработки.
    try:
        if args.mode == "slice":
            operation = create_slicer(args.thickness)
            logging.info(
                "Создана фабрика нарезки. Толщина: %s мм.",
                args.thickness,
            )
        elif args.mode == "marinate":
            operation = create_marinator(args.sauce)
            logging.info(
                "Создана фабрика маринования. Соус: %s.",
                args.sauce,
            )
        elif args.mode == "heat":
            operation = create_heater(args.temperature)
            logging.info(
                "Создана фабрика нагрева. Температура: %s.",
                args.temperature,
            )
        else:
            print(f"Ошибка: неизвестный режим — {args.mode}")
            logging.error("Неизвестный режим обработки: %s", args.mode)
            return 2

        logging.info("Начата обработка ингредиентов.")
        pipeline = CookingPipeline([operation])
        result = pipeline.process(ingredients)
        print("Результат обработки:", result)
        logging.info("Обработка ингредиентов завершена.")

    except (ValueError, TypeError) as error:
        print(f"Ошибка обработки: {error}")
        logging.exception("Ошибка при обработке ингредиентов.")
        return 1

    # Сохранение результата.
    logging.info("Начато сохранение результата.")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as file:
            for ingredient in result:
                file.write(f"{ingredient}\n")

        print(f"Результат сохранён в файл: {output_path}")
        logging.info("Результат сохранён: %s", output_path)

    except PermissionError:
        print(f"Ошибка: нет доступа для записи — {output_path}")
        logging.error("Нет доступа для записи результата.")
        return 1
    except OSError as error:
        print(f"Ошибка сохранения результата: {error}")
        logging.exception("Ошибка при сохранении результата.")
        return 1

    logging.info("Работа приложения завершена.")
    return 0


def main(args=None):
    """Позволяет запускать CLI как напрямую, так и через main.py."""
    if args is None:
        args = parse_args()
    return run_application(args)
