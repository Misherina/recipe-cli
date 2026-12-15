"""Класс-конвейер для последовательной обработки ингредиентов."""

from collections.abc import Callable, Iterable, Iterator

Transformer = Callable[[list[str]], list[str]]


class CookingPipeline:
    """Хранит преобразователи и применяет их последовательно."""

    def __init__(self, operations: Iterable[Transformer]) -> None:
        """Инициализирует конвейер набором операций."""
        self.operations = list(operations)

    def process(self, ingredients: list[str]) -> list[str]:
        """Применяет все операции к копии входного списка."""
        result = list(ingredients)
        for operation in self.operations:
            result = operation(result)
        return result

    def __len__(self) -> int:
        """Возвращает число операций в конвейере."""
        return len(self.operations)

    def __iter__(self) -> Iterator[Transformer]:
        """Возвращает итератор операций конвейера."""
        return iter(self.operations)
