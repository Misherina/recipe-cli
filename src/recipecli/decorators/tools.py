"""Декораторы логирования, подсчёта вызовов и повторных попыток."""

import logging
from collections.abc import Callable
from functools import wraps
from typing import Any, TypeVar, cast

F = TypeVar("F", bound=Callable[..., Any])


def log_calls(func: F) -> F:
    """Записывает DEBUG-сообщения о вызове и завершении функции."""
    logger = logging.getLogger("recipecli")

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("Вызов функции: %s", func.__name__)
        result = func(*args, **kwargs)
        logger.debug("Функция %s завершена", func.__name__)
        return result

    return cast(F, wrapper)


def count_calls(func: F) -> F:
    """Подсчитывает количество вызовов декорированной функции."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0  # type: ignore[attr-defined]
    return cast(F, wrapper)


def retry(times: int = 3) -> Callable[[F], F]:
    """Повторяет вызов функции при ValueError не более times раз."""
    if times < 1:
        raise ValueError("Количество попыток должно быть положительным")

    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_error: ValueError | None = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except ValueError as error:
                    last_error = error
            if last_error is not None:
                raise last_error
            raise RuntimeError("Повторные попытки не выполнены")
        return cast(F, wrapper)
    return decorator
