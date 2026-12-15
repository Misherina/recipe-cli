"""Фабрики функций для обработки ингредиентов."""
def create_slicer(thickness):
    if thickness <= 0:
        raise ValueError("Толщина нарезки должна быть положительной")
    """Создаёт функцию для нарезки ингредиентов."""

    def slicer(ingredients):
        return [f"{item}_sliced_{thickness}mm" for item in ingredients]

    slicer.__name__ = f"slicer({thickness})"
    return slicer


def create_marinator(sauce):
    """Создаёт функцию для маринования ингредиентов."""

    def marinator(ingredients):
        return [f"{item}_in_{sauce}" for item in ingredients]

    marinator.__name__ = f"marinator({sauce})"
    return marinator


def create_heater(temperature):
    """Создаёт функцию для нагрева ингредиентов."""

    def heater(ingredients):
        return [f"{item}_heated_{temperature}C" for item in ingredients]

    heater.__name__ = f"heater({temperature})"
    return heater


def create_pipeline(operations):
    """Объединяет несколько операций в конвейер."""

    ops = list(operations)

    def pipeline(ingredients):
        result = list(ingredients)

        for op in ops:
            result = op(result)

        return result

    return pipeline
