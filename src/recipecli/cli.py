"""CLI, файловый ввод-вывод и обработка ошибок.

Модуль реализует интерфейс Recipe CLI.
"""

import argparse
import logging
import math
import sys
from pathlib import Path
from typing import Sequence

from .analyzers import Recipe
from .decorators import log_calls
from .factories import create_heater, create_marinator, create_slicer
from .pipeline import CookingPipeline
from .logger import setup_logging


EXIT_OK = 0
EXIT_INPUT_ERROR = 1
EXIT_OUTPUT_ERROR = 2
EXIT_FORMAT_ERROR = 3


def positive_float(value: str) -> float:
    """Преобразует аргумент в положительное конечное число."""
    try:
        number = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Значение должно быть числом."
        ) from error
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть положительным числом."
        )
    return number


def positive_int(value: str) -> int:
    """Преобразует аргумент в положительное целое число."""
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Значение должно быть целым числом."
        ) from error
    if number <= 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть положительным целым числом."
        )
    return number


def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов приложения."""
    parser = argparse.ArgumentParser(
        description=(
            "CLI-утилита для обработки списка ингредиентов (Closure_3)."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/input.txt -m process --thickness 3\n"
            "  python main.py -i data/input.txt -m process "
            "--sauce pesto --temperature 200\n"
            "  python main.py -i data/input.txt -m analyze --thickness 2 -v\n"
            "  python main.py -i data/input.txt -m stats"
        ),
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="Путь к входному TXT-файлу."
    )
    parser.add_argument(
        "-o", "--output", default="data/output.txt",
        help="Путь к выходному TXT-файлу."
    )
    parser.add_argument(
        "-m", "--mode", choices=("process", "analyze", "stats"),
        default="process", help="Режим: process, analyze или stats."
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="Подробный вывод и логирование каждого шага."
    )
    parser.add_argument(
        "--thickness", type=positive_float, default=None,
        help=(
            "Толщина нарезки в мм; если не задана, "
            "нарезка не применяется."
        )
    )
    parser.add_argument(
        "--sauce", type=str, default=None,
        help=(
            "Название соуса; если не задано, "
            "маринование не применяется."
        )
    )
    parser.add_argument(
        "--temperature", type=positive_int, default=None,
        help=(
            "Температура нагрева в °C; если не задана, "
            "нагрев не применяется."
        )
    )
    return parser


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    return build_parser().parse_args(argv)


def configure_logging(verbose: bool = False) -> logging.Logger:
    """Настраивает вывод журнала в консоль и data/app.log."""
    return setup_logging(Path("data") / "app.log", verbose)


def load_data(input_path: Path) -> list[str]:
    """Читает TXT-файл и возвращает непустые строки-ингредиенты."""
    if input_path.is_dir():
        raise IsADirectoryError(str(input_path))
    if not input_path.exists():
        raise FileNotFoundError(str(input_path))
    if input_path.suffix.lower() != ".txt":
        raise ValueError("Поддерживаются только TXT-файлы.")
    content = input_path.read_text(encoding="utf-8")
    lines = content.lstrip("\ufeff").splitlines()
    ingredients = [line.strip() for line in lines if line.strip()]
    if any("," in item or ";" in item for item in ingredients):
        raise ValueError(
            "Каждый ингредиент должен находиться на отдельной строке."
        )
    return ingredients


def save_data(output_path: Path, ingredients: list[str]) -> None:
    """Создаёт родительские каталоги и сохраняет результат в UTF-8."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        "".join(f"{ingredient}\n" for ingredient in ingredients),
        encoding="utf-8",
    )


def build_operations(args: argparse.Namespace, verbose: bool = False) -> list:
    """Создаёт только те фабрики, параметры которых передал пользователь."""
    logger = logging.getLogger("recipecli")
    operations = []
    factories = (
        (args.thickness, create_slicer, "нарезка"),
        (args.sauce, create_marinator, "маринование"),
        (args.temperature, create_heater, "нагрев"),
    )
    for value, factory, label in factories:
        if value is not None:
            operation = factory(value)
            if verbose:
                operation = log_calls(operation)
            operations.append(operation)
            logger.info(
                "Добавлена операция %s; параметр=%s", label, value
            )
    if not operations:
        logger.warning(
            "Фильтры не заданы — данные возвращаются без изменений."
        )
    return operations


def mode_process(data: list[str], args: argparse.Namespace) -> list[str]:
    """Обрабатывает данные через класс-конвейер и фабрики ЛР 8."""
    logger = logging.getLogger("recipecli")
    operations = build_operations(args, args.verbose)
    result = CookingPipeline(operations).process(data)
    logger.info(
        "Режим process завершён: %d элементов", len(result)
    )
    return result


def mode_analyze(
    data: list[str], args: argparse.Namespace
) -> tuple[list[str], list[str]]:
    """Применяет операции через анализатор Recipe и возвращает историю."""
    logger = logging.getLogger("recipecli")
    operations = build_operations(args, args.verbose)
    analyzer = Recipe(data)
    result = list(data)
    for operation in operations:
        result = analyzer(operation)
        logger.info(
            "Анализатор применил %s; элементов после операции: %d",
            operation.__name__, len(analyzer)
        )
    return result, analyzer.history()


def mode_stats(data: list[str]) -> dict[str, int | float]:
    """Вычисляет предметную статистику списка ингредиентов."""
    analyzer = Recipe(data)
    lengths = [len(item) for item in data]
    return {
        "Количество ингредиентов": len(analyzer),
        "Количество уникальных": len(set(data)),
        "Самая короткая строка": min(lengths, default=0),
        "Самая длинная строка": max(lengths, default=0),
        "Средняя длина названия": (
            round(sum(lengths) / len(lengths), 2) if lengths else 0
        ),
    }


def run_application(args: argparse.Namespace) -> int:
    """Выполняет выбранный режим приложения и возвращает код выхода."""
    try:
        configure_logging(args.verbose)
    except OSError as error:
        sys.stderr.write(f"Ошибка настройки журнала: {error}\n")
        return EXIT_OUTPUT_ERROR

    logger = logging.getLogger("recipecli")
    input_path = Path(args.input)
    output_path = Path(args.output)
    logger.info("Запуск Recipe CLI, версия 1.0.0")
    logger.info(
        "Аргументы: input=%s output=%s mode=%s verbose=%s "
        "thickness=%s sauce=%s temperature=%s",
        input_path, output_path, args.mode, args.verbose,
        args.thickness, args.sauce, args.temperature
    )

    try:
        data = load_data(input_path)
    except FileNotFoundError:
        message = f"Ошибка: файл не найден — {input_path}"
        logger.error(message)
        return EXIT_INPUT_ERROR
    except IsADirectoryError:
        message = f"Ошибка: вместо файла указана папка — {input_path}"
        logger.error(message)
        return EXIT_INPUT_ERROR
    except PermissionError:
        message = f"Ошибка: нет прав на чтение — {input_path}"
        logger.error(message)
        return EXIT_INPUT_ERROR
    except ValueError as error:
        message = f"Ошибка формата входных данных: {error}"
        logger.error(message)
        return EXIT_FORMAT_ERROR
    except OSError as error:
        message = f"Ошибка чтения файла: {error}"
        logger.exception(message)
        return EXIT_INPUT_ERROR

    logger.info("Загружен файл: %s (%d ингредиентов)", input_path, len(data))
    if not data:
        logger.warning(
            "Предупреждение: входной файл пуст; "
            "обработка продолжена с пустыми данными."
        )
        logger.warning("Входной файл пуст.")
    if args.verbose:
        logger.debug("Загружено ингредиентов: %d", len(data))
        logger.debug("Исходные данные: %s", data)

    history: list[str] = []
    try:
        if args.mode == "process":
            result = mode_process(data, args)
        elif args.mode == "analyze":
            result, history = mode_analyze(data, args)
            logger.info("История операций: %s", history)
            logger.info("Количество элементов: %d", len(result))
        else:
            stats = mode_stats(data)
            for label, value in stats.items():
                logger.info("%s: %s", label, value)
            logger.info("Фильтры не применялись: выбран режим stats.")
            logger.info("Статистика рассчитана: %s", stats)
            logger.info("Сохранение файла не требуется для режима stats.")
            logger.info("Работа приложения завершена с кодом 0.")
            return EXIT_OK
    except (TypeError, ValueError) as error:
        message = f"Ошибка обработки данных: {error}"
        logger.exception(message)
        return EXIT_FORMAT_ERROR

    if args.verbose:
        logger.debug("Результат: %s", result)
        logger.debug(
            "Подробный режим: результат содержит %d элементов", len(result)
        )
    logger.info(
        "Обработка завершена; элементов после обработки: %d", len(result)
    )

    try:
        save_data(output_path, result)
    except PermissionError:
        message = f"Ошибка: нет прав на запись — {output_path}"
        logger.error(message)
        return EXIT_OUTPUT_ERROR
    except OSError as error:
        message = f"Ошибка сохранения результата: {error}"
        logger.exception(message)
        return EXIT_OUTPUT_ERROR

    logger.info("Результат сохранён: %s", output_path)
    logger.info("Работа приложения завершена с кодом 0.")
    return EXIT_OK


def main(argv: Sequence[str] | None = None) -> int:
    """Точка входа: разбор аргументов и запуск приложения."""
    args = parse_args(argv)
    return run_application(args)
