
"""Главный модуль приложения Recipe CLI."""

import argparse
import sys

from recipecli.cli import run_application


def positive_float(value):
    """Проверяет, что число больше нуля."""
    try:
        number = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "Значение должно быть числом."
        )

    if number <= 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть больше нуля."
        )

    return number


def positive_int(value):
    """Проверяет, что целое число больше нуля."""
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "Значение должно быть целым числом."
        )

    if number <= 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть больше нуля."
        )

    return number


def create_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="CLI-утилита для обработки ингредиентов.",
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/ingredients.txt -m slice\n"
            "  python main.py -i data/ingredients.txt -m slice --thickness 3\n"
            "  python main.py -i data/ingredients.txt -m heat --temperature 200\n"
            "  python main.py -i data/ingredients.txt -m marinate --sauce pesto -v"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Путь к входному TXT-файлу с ингредиентами."
    )

    parser.add_argument(
        "-o",
        "--output",
        default="output/result.txt",
        help="Путь для сохранения результата."
    )

    parser.add_argument(
        "-m",
        "--mode",
        choices=["slice", "marinate", "heat"],
        default="slice",
        help="Режим обработки: slice, marinate или heat."
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Включить подробный вывод."
    )

    parser.add_argument(
        "--thickness",
        type=positive_float,
        default=5.0,
        help="Толщина нарезки в мм (по умолчанию: 5)."
    )

    parser.add_argument(
        "--temperature",
        type=positive_int,
        default=180,
        help="Температура нагрева в градусах C (по умолчанию: 180)."
    )

    parser.add_argument(
        "--sauce",
        type=str,
        default="tomato_sauce",
        help="Название соуса для маринования."
    )

    return parser


def main():
    """Запускает приложение и возвращает код завершения."""
    parser = create_parser()
    args = parser.parse_args()

    return run_application(args)


if __name__ == "__main__":
    sys.exit(main())
