import unittest

import sys
from recipecli import log_calls, count_calls, retry
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
    CookingPipeline,
    Recipe,
)


class TestFactories(unittest.TestCase):

    def test_create_slicer(self):
        slicer = create_slicer(5)

        ingredients = ["tomato", "potato"]
        result = slicer(ingredients)

        expected = [
            "tomato_sliced_5mm",
            "potato_sliced_5mm"
        ]

        self.assertEqual(result, expected)

    def test_create_marinator(self):
        marinator = create_marinator("tomato_sauce")

        ingredients = ["tomato", "potato"]
        result = marinator(ingredients)

        expected = [
            "tomato_in_tomato_sauce",
            "potato_in_tomato_sauce"
        ]

        self.assertEqual(result, expected)

    def test_create_heater(self):
        heater = create_heater(180)

        ingredients = ["tomato", "potato"]
        result = heater(ingredients)

        expected = [
            "tomato_heated_180C",
            "potato_heated_180C"
        ]

        self.assertEqual(result, expected)

    def test_create_pipeline(self):
        slicer = create_slicer(5)
        marinator = create_marinator("tomato_sauce")
        heater = create_heater(180)

        pipeline = create_pipeline([slicer, marinator, heater])

        ingredients = ["tomato", "potato"]
        result = pipeline(ingredients)

        expected = [
            "tomato_sliced_5mm_in_tomato_sauce_heated_180C",
            "potato_sliced_5mm_in_tomato_sauce_heated_180C"
        ]

        self.assertEqual(result, expected)

    def test_create_slicer_invalid_thickness(self):
        with self.assertRaises(ValueError):
            create_slicer(0)

        with self.assertRaises(ValueError):
            create_slicer(-5)
class TestCookingPipeline(unittest.TestCase):

    def test_process(self):
        slicer = create_slicer(5)
        marinator = create_marinator("tomato_sauce")

        pipeline = CookingPipeline([slicer, marinator])

        ingredients = ["tomato", "potato"]
        result = pipeline.process(ingredients)

        expected = [
            "tomato_sliced_5mm_in_tomato_sauce",
            "potato_sliced_5mm_in_tomato_sauce"
        ]

        self.assertEqual(result, expected)
    def test_pipeline_length(self):
        slicer = create_slicer(5)
        marinator = create_marinator("tomato_sauce")

        pipeline = CookingPipeline([slicer, marinator])

        self.assertEqual(len(pipeline), 2)
    def test_pipeline_iteration(self):
        slicer = create_slicer(5)
        marinator = create_marinator("tomato_sauce")

        pipeline = CookingPipeline([slicer, marinator])

        operations = list(pipeline)

        self.assertEqual(operations, [slicer, marinator])
class TestRecipe(unittest.TestCase):

    def test_recipe_call(self):
        recipe = Recipe(["tomato", "potato"])
        slicer = create_slicer(5)

        result = recipe(slicer)

        self.assertEqual(
            result,
            ["tomato_sliced_5mm", "potato_sliced_5mm"]
        )

    def test_recipe_history(self):
        recipe = Recipe(["tomato"])
        slicer = create_slicer(5)

        recipe(slicer)

        self.assertEqual(recipe.history(), ["slicer(5)"])

class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def example():
            return "OK"

        example()
        example()
        example()

        self.assertEqual(example.call_count, 3)

    def test_retry(self):
        attempts = {"count": 0}

        @retry(times=3)
        def unstable_function():
            attempts["count"] += 1

            if attempts["count"] < 3:
                raise ValueError("Ошибка")

            return "Успех"

        result = unstable_function()

        self.assertEqual(result, "Успех")
        self.assertEqual(attempts["count"], 3)

    def test_log_calls(self):
        @log_calls
        def example():
            return "OK"

        with self.assertLogs(level="INFO") as logs:
            result = example()

        self.assertEqual(result, "OK")
        self.assertTrue(
            any("Вызов функции: example" in message for message in logs.output)
        )
if __name__ == "__main__":
    unittest.main()