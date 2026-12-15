"""Декораторы для контроля выполнения функций."""

import logging
from functools import wraps


def log_calls(func):
    """Записывает информацию о вызове функции в лог."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Вызов функции: %s", func.__name__)

        result = func(*args, **kwargs)

        logging.info("Результат выполнения: %s", result)
        return result

    return wrapper


def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    """Повторяет вызов функции при возникновении ошибки."""

    if times < 1:
        raise ValueError("Количество попыток должно быть положительным")

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None

            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except ValueError as error:
                    last_error = error

            raise last_error

        return wrapper

    return decorator