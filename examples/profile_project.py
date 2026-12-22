"""Профилирование режимов Recipe CLI с помощью cProfile и timeit."""

import cProfile
import io
import logging
import pstats
import platform
import sys
import timeit
from argparse import Namespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from recipecli.cli import mode_analyze, mode_process, mode_stats  # noqa: E402


def main() -> None:
    """Запускает одинаковые измерения для трёх режимов приложения."""
    logger = logging.getLogger("recipecli")
    logger.addHandler(logging.NullHandler())
    logger.setLevel(logging.CRITICAL)

    ingredients = [f"ingredient_{index:04d}" for index in range(1000)]
    args = Namespace(
        thickness=3.0, sauce="pesto", temperature=180, verbose=False
    )
    scenarios = {
        "process": lambda: mode_process(ingredients, args),
        "analyze": lambda: mode_analyze(ingredients, args),
        "stats": lambda: mode_stats(ingredients),
    }

    print(f"Python: {sys.version.split()[0]}")
    print(f"Платформа: {platform.platform()}")
    print(f"Количество ингредиентов: {len(ingredients)}")
    print("timeit: 500 повторений; cProfile: 100 повторений")

    for name, scenario in scenarios.items():
        elapsed = timeit.Timer(scenario).timeit(number=500)
        print(
            f"\n{name}: {elapsed:.6f} с суммарно; "
            f"{elapsed / 500 * 1000:.6f} мс/вызов"
        )

        profiler = cProfile.Profile()
        profiler.enable()
        for _ in range(100):
            scenario()
        profiler.disable()

        output = io.StringIO()
        pstats.Stats(profiler, stream=output).strip_dirs().sort_stats(
            "cumulative"
        ).print_stats(8)
        print("Топ функций по cumulative time:")
        print(output.getvalue())


if __name__ == "__main__":
    main()
