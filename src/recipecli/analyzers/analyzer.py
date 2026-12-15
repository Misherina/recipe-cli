"""Класс для анализа и обработки рецептов."""
class Recipe:
    def __init__(self, ingredients):
        self._ingredients = list(ingredients)
        self._history = []

    def __call__(self, operation):
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)
        return self._ingredients

    def __len__(self):
        return len(self._ingredients)

    def __str__(self):
        return f"Рецепт: {', '.join(self._ingredients)}"

    def history(self):
        return self._history.copy()
