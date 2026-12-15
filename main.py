"""Точка входа CLI-утилиты Recipe CLI."""

import sys
from pathlib import Path

# Позволяет запускать проект из корня без предварительной установки.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from recipecli.cli import main


if __name__ == "__main__":
    sys.exit(main())
