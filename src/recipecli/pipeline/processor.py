"""Класс для последовательной обработки ингредиентов."""


class CookingPipeline:

    def __init__(self, operations):
        self.operations = list(operations)

    def process(self, ingredients):
        result = list(ingredients)

        for operation in self.operations:
            result = operation(result)

        return result

    def __len__(self):
        return len(self.operations)

    def __iter__(self):
        return iter(self.operations)