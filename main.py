
"""Главный модуль приложения Recipe CLI."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from recipecli import (
    create_slicer,
    create_marinator,
    create_heater,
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

    with open(args.input, "r", encoding="utf-8") as file:
        ingredients = [
            line.strip()
            for line in file
            if line.strip()
        ]

    if args.mode == "slice":
        operation = create_slicer(5)

    elif args.mode == "marinate":
        operation = create_marinator("tomato_sauce")

    else:
        operation = create_heater(180)

    result = operation(ingredients)

    print("Исходные ингредиенты:", ingredients)
    print("Результат обработки:", result)


if __name__ == "__main__":
    main()
