
"""Главный модуль приложения Recipe CLI."""

import argparse
import sys
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from recipecli import (
    create_slicer,
    create_marinator,
    create_heater,
)

logging.basicConfig(
    filename="data/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def create_parser():
    parser = argparse.ArgumentParser(
        description="Обработка ингредиентов и рецептов."
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Путь к входному файлу с ингредиентами."
    )

    parser.add_argument(
        "-m",
        "--mode",
        choices=["slice", "marinate", "heat"],
        default="slice",
        help="Режим обработки ингредиентов."
    )

    return parser


def main():
    parser = create_parser()
    args = parser.parse_args()

    input_path = Path(args.input)

    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    logging.info(f"Запуск программы. Файл: {input_path}, режим: {args.mode}")

    try:
        with input_path.open("r", encoding="utf-8") as file:
            ingredients = [
                line.strip()
                for line in file
                if line.strip()
            ]
    except FileNotFoundError:
        logging.error(f"Файл не найден: {input_path}")
        print(f"Ошибка: файл не найден — {input_path}")
        sys.exit(1)

    except PermissionError:
        logging.error(f"Нет доступа для чтения файла: {input_path}")
        print(f"Ошибка: нет доступа для чтения файла — {input_path}")
        sys.exit(1)

    if not ingredients:
        logging.warning("Входной файл пустой.")
        print("Предупреждение: файл пустой.")
    if args.mode == "slice":
        operation = create_slicer(5)

    elif args.mode == "marinate":
        operation = create_marinator("tomato_sauce")

    else:
        operation = create_heater(180)

    result = operation(ingredients)

    print("Исходные ингредиенты:", ingredients)
    print("Результат обработки:", result)
    output_path = output_dir / "result.txt"

    try:
        with output_path.open("w", encoding="utf-8") as file:
            for ingredient in result:
                file.write(ingredient + "\n")

        print(f"Результат сохранён в файл: {output_path}")

    except PermissionError:
        logging.error(f"Нет доступа для записи в файл: {output_path}")
        print(f"Ошибка: нет доступа для записи — {output_path}")
        sys.exit(2)

if __name__ == "__main__":
    main()
