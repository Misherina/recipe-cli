# -*- coding: utf-8 -*-
"""Исправленная версия задания Closure_3 (ЛР № 11).

Исходный buggy_script.py сохраните отдельно: он нужен для демонстрации
поиска ошибок в PyCharm Debugger.
"""

import functools
from typing import Callable, List, Optional

Ingredient = str
Operation = Callable[[List[Ingredient]], List[Ingredient]]


def create_slicer(thickness: float) -> Operation:
    """Возвращает операцию нарезки ингредиентов."""
    def slicer(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"{ing}_sliced_{thickness}mm" for ing in ingredients]
    slicer.__name__ = f"slicer({thickness}mm)"
    return slicer


def create_marinator(sauce: str) -> Operation:
    """Возвращает операцию маринования всех ингредиентов."""
    def marinator(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"{ing}_in_{sauce}" for ing in ingredients]
    marinator.__name__ = f"marinator('{sauce}')"
    return marinator


def create_heater(temperature: int) -> Operation:
    """Возвращает операцию нагрева ингредиентов."""
    def heater(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"{ing}_heated_{temperature}C" for ing in ingredients]
    heater.__name__ = f"heater({temperature})"
    return heater


def create_pipeline(operations: List[Operation]) -> Operation:
    """Применяет все операции последовательно слева направо."""
    def pipeline(ingredients: List[Ingredient]) -> List[Ingredient]:
        result = list(ingredients)
        for op in operations:
            result = op(result)
        return result
    pipeline.__name__ = "pipeline"
    return pipeline


def log_calls(func: Callable) -> Callable:
    """Декоратор, логирующий вызовы функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}")
        return result
    return wrapper


def count_calls(func: Callable) -> Callable:
    """Декоратор, считающий количество вызовов функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторяет вызов функции до times раз при исключении."""
    if times <= 0:
        raise ValueError("times должно быть положительным числом")

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    print(f"[RETRY] Попытка {attempt + 1}/{times} не удалась: {exc}")
            raise last_exception
        return wrapper
    return decorator


class Recipe:
    """Класс-рецепт, хранящий ингредиенты и историю операций."""

    def __init__(
        self,
        ingredients: List[Ingredient],
        history: Optional[List[str]] = None,
    ):
        self._ingredients = list(ingredients)
        self._history = list(history) if history is not None else []

    def __call__(self, operation: Callable) -> None:
        self._ingredients = operation(self._ingredients)
        name = getattr(operation, "__name__", str(operation))
        self._history.append(name)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        preview = self._ingredients[:3]
        lines = [f"  - {ing}" for ing in preview]
        result = "Рецепт:\n" + "\n".join(lines)
        if len(self._ingredients) > 3:
            result += f"\n  ... и ещё {len(self._ingredients) - 3} ингредиентов"
        return result

    def history(self) -> List[str]:
        return list(self._history)

    @property
    def ingredients(self) -> List[Ingredient]:
        return list(self._ingredients)


class CookingPipeline:
    """Класс-конвейер, последовательно применяющий операции."""

    def __init__(self, operations: List[Operation]):
        self._operations = list(operations)

    def process(self, ingredients: List[Ingredient]) -> List[Ingredient]:
        current = list(ingredients)
        for op in self._operations:
            name = getattr(op, "__name__", str(op))
            current = op(current)
            print(f"[{name}] ингредиентов: {len(current)}")
        print(f"[FINAL] Итоговый результат: {len(current)} ингредиентов")
        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)


INGREDIENTS = ["курица", "лук", "морковь", "картофель"]


if __name__ == "__main__":
    print("=" * 60)
    print("Проверка исправленного скрипта (Closure_3)")
    print("=" * 60)

    print("\n--- Тест 1: Нарезка ---")
    print(create_slicer(2.0)(["морковь"]))

    print("\n--- Тест 2: Маринование ---")
    print(create_marinator("соевый")(INGREDIENTS))

    print("\n--- Тест 3: Нагрев ---")
    print(create_heater(180)(["курица"]))

    print("\n--- Тест 4: Все операции конвейера ---")
    pipeline = create_pipeline([
        create_slicer(2.0),
        create_marinator("соевый"),
        create_heater(180),
        create_slicer(5.0),
    ])
    print(pipeline(["морковь"]))

    print("\n--- Тест 5: Независимость объектов ---")
    recipe1 = Recipe(INGREDIENTS)
    recipe2 = Recipe(INGREDIENTS)
    recipe1(create_slicer(2.0))
    print("История recipe1:", recipe1.history())
    print("История recipe2:", recipe2.history())
    print("Ингредиенты recipe2:", recipe2.ingredients)

    print("\n--- Тест 6: Первые три ингредиента ---")
    print(Recipe(INGREDIENTS))

    print("\n--- Тест 7: Возвращаемый результат ---")
    result = CookingPipeline([create_heater(180)]).process(INGREDIENTS)
    print("Тип результата:", type(result).__name__)
    print("Результат:", result)
