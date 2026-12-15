"""Класс-анализатор рецепта с историей преобразований."""

from collections.abc import Callable

Operation = Callable[[list[str]], list[str]]


class Recipe:
    """Хранит список ингредиентов и историю применённых операций."""

    def __init__(self, ingredients: list[str]) -> None:
        """Создаёт рецепт из списка ингредиентов."""
        self._ingredients = list(ingredients)
        self._history: list[str] = []

    def __call__(self, operation: Operation) -> list[str]:
        """Применяет операцию и сохраняет её имя в истории."""
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)
        return self._ingredients

    def __len__(self) -> int:
        """Возвращает количество ингредиентов."""
        return len(self._ingredients)

    def __str__(self) -> str:
        """Возвращает текстовое представление рецепта."""
        return f"Рецепт: {', '.join(self._ingredients)}"

    def history(self) -> list[str]:
        """Возвращает копию истории операций."""
        return self._history.copy()
