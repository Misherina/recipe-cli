import unittest

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipecli import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
    CookingPipeline,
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
if __name__ == "__main__":
    unittest.main()