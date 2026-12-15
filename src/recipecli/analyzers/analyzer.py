"""Класс для анализа и обработки рецептов."""


class Recipe:

    def __init__(self, ingredients):
        """Создаёт рецепт из списка ингредиентов."""
        self._ingredients = list(ingredients)
        self._history = []

    def __call__(self, operation):
        """Применяет операцию к ингредиентам и сохраняет её название."""
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)
        return self._ingredients

    def __len__(self):
        """Возвращает количество ингредиентов."""
        return len(self._ingredients)

    def __str__(self):
        """Возвращает текстовое представление рецепта."""
        return f"Рецепт: {', '.join(self._ingredients)}"

    def history(self):
        """Возвращает копию истории операций."""
        return self._history.copy()