"""Настройка логирования приложения Recipe CLI."""

import logging
from pathlib import Path


def setup_logging(log_file: Path, verbose: bool = False) -> logging.Logger:
    """Настраивает вывод логов в консоль и файл.

    В обычном режиме показываются INFO и более важные сообщения.
    При verbose=True дополнительно показываются DEBUG-сообщения.
    Файл открывается в режиме добавления.
    """
    log_file = Path(log_file)
    log_file.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("recipecli")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    # Не допускаем повторного вывода при повторной настройке логгера.
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    level = logging.DEBUG if verbose else logging.INFO
    formatter = logging.Formatter(
        fmt="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
