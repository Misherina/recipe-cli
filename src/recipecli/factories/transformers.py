        """Фабрики функций-преобразователей для ингредиентов."""

from collections.abc import Callable, Iterable
from typing import TypeAlias

IngredientList: TypeAlias = list[str]
Transformer: TypeAlias = Callable[[IngredientList], IngredientList]


def create_slicer(thickness: float) -> Transformer:
    """Создаёт функцию для нарезки ингредиентов."""
    if thickness <= 0:
        raise ValueError("Толщина нарезки должна быть положительной")

    def slicer(ingredients: IngredientList) -> IngredientList:
        return [f"{item}_sliced_{thickness:g}mm" for item in ingredients]

    slicer.__name__ = f"slicer({thickness:g})"
    return slicer


def create_marinator(sauce: str) -> Transformer:
    """Создаёт функцию для маринования ингредиентов."""
    def marinator(ingredients: IngredientList) -> IngredientList:
        return [f"{item}_in_{sauce}" for item in ingredients]

    marinator.__name__ = f"marinator({sauce})"
    return marinator


def create_heater(temperature: int) -> Transformer:
    """Создаёт функцию для нагрева ингредиентов."""
    def heater(ingredients: IngredientList) -> IngredientList:
        return [f"{item}_heated_{temperature}C" for item in ingredients]

    heater.__name__ = f"heater({temperature})"
    return heater


def create_pipeline(operations: Iterable[Transformer]) -> Transformer:
    """Объединяет несколько операций в одну функцию-конвейер."""
    ops = list(operations)

    def pipeline(ingredients: IngredientList) -> IngredientList:
        result = list(ingredients)
        for operation in ops:
            result = operation(result)
        return result

    return pipeline


__all__ = [
    "IngredientList", "Transformer", "create_slicer",
    "create_marinator", "create_heater", "create_pipeline",
]
