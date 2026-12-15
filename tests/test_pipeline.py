"""Тесты класса-конвейера."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import unittest

from recipecli.factories import create_heater, create_slicer
from recipecli.pipeline import CookingPipeline


class TestCookingPipeline(unittest.TestCase):
    """Проверяет обработку, длину и итерацию конвейера."""

    def test_process(self):
        pipeline = CookingPipeline([create_slicer(2), create_heater(150)])
        self.assertEqual(
            pipeline.process(["carrot"]),
            ["carrot_sliced_2mm_heated_150C"],
        )

    def test_len(self):
        self.assertEqual(len(CookingPipeline([create_slicer(2)])), 1)

    def test_iteration(self):
        operations = [create_slicer(2), create_heater(150)]
        self.assertEqual(list(CookingPipeline(operations)), operations)

    def test_empty_pipeline_returns_copy(self):
        source = ["tomato"]
        result = CookingPipeline([]).process(source)
        self.assertEqual(result, source)
        self.assertIsNot(result, source)


if __name__ == "__main__":
    unittest.main()
