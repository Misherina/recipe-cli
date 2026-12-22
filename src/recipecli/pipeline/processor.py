"""Класс-конвейер для последовательной обработки ингредиентов."""

import logging
from collections.abc import Callable, Iterable, Iterator

Transformer = Callable[[list[str]], list[str]]


class CookingPipeline:
    """Хранит преобразователи и применяет их последовательно."""

    def __init__(self, operations: Iterable[Transformer]) -> None:
        """Инициализирует конвейер набором операций."""
        self.operations = list(operations)
        self.logger = logging.getLogger("recipecli")

    def process(self, ingredients: list[str]) -> list[str]:
        """Применяет все операции к копии входного списка."""
        result = list(ingredients)
        self.logger.debug(
            "Запуск конвейера: операций=%d, ингредиентов=%d",
            len(self.operations), len(result),
        )
        for index, operation in enumerate(self.operations, start=1):
            self.logger.debug(
                "Шаг %d/%d: запуск операции %s",
                index, len(self.operations), operation.__name__,
            )
            result = operation(result)
            self.logger.debug(
                "Шаг %d/%d завершён: получено %d ингредиентов",
                index, len(self.operations), len(result),
            )
        return result

    def __len__(self) -> int:
        """Возвращает число операций в конвейере."""
        return len(self.operations)

    def __iter__(self) -> Iterator[Transformer]:
        """Возвращает итератор операций конвейера."""
        return iter(self.operations)
