
"""Декораторы для контроля выполнения функций."""


from functools import wraps


def log_calls(func):
    """Выводит информацию о вызове функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызов функции: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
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

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None

            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_error = error

            raise last_error

        return wrapper

    return decorator
