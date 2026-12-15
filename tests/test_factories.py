"""Дымовые тесты фабрик Closure_3."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import unittest

from recipecli.factories import (
    create_heater, create_marinator, create_pipeline, create_slicer,
)


class TestFactories(unittest.TestCase):
    """Проверяет фабрики преобразования ингредиентов."""

    def test_slicer(self):
        self.assertEqual(create_slicer(3)(["tomato"]), ["tomato_sliced_3mm"])

    def test_marinator(self):
        self.assertEqual(create_marinator("pesto")(["tomato"]), ["tomato_in_pesto"])

    def test_heater(self):
        self.assertEqual(create_heater(200)(["tomato"]), ["tomato_heated_200C"])

    def test_pipeline_factory(self):
        pipeline = create_pipeline([create_slicer(2), create_heater(100)])
        self.assertEqual(
            pipeline(["potato"]),
            ["potato_sliced_2mm_heated_100C"],
        )

    def test_slicer_rejects_non_positive_value(self):
        for value in (0, -1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                create_slicer(value)


if __name__ == "__main__":
    unittest.main()
