"""Тесты класса-анализатора Recipe."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import unittest

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer


class TestRecipe(unittest.TestCase):
    """Проверяет состояние и историю анализатора."""

    def test_call_applies_operation(self):
        recipe = Recipe(["tomato"])
        self.assertEqual(recipe(create_slicer(4)), ["tomato_sliced_4mm"])

    def test_history(self):
        recipe = Recipe(["tomato"])
        recipe(create_slicer(4))
        self.assertEqual(recipe.history(), ["slicer(4)"])

    def test_len_and_string(self):
        recipe = Recipe(["tomato", "potato"])
        self.assertEqual(len(recipe), 2)
        self.assertIn("tomato", str(recipe))

    def test_history_returns_copy(self):
        recipe = Recipe(["tomato"])
        history = recipe.history()
        history.append("fake")
        self.assertEqual(recipe.history(), [])


if __name__ == "__main__":
    unittest.main()
