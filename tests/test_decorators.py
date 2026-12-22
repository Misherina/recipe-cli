"""Тесты декораторов Closure_3."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import unittest

from recipecli.decorators import count_calls, log_calls, retry


class TestDecorators(unittest.TestCase):
    """Проверяет декораторы."""

    def test_count_calls(self):
        @count_calls
        def sample():
            return "ok"

        sample()
        sample()
        self.assertEqual(sample.call_count, 2)

    def test_log_calls(self):
        @log_calls
        def sample():
            return "ok"

        with self.assertLogs("recipecli", level="DEBUG") as captured:
            self.assertEqual(sample(), "ok")
        self.assertTrue(any("Вызов функции" in line for line in captured.output))

    def test_retry_repeats_after_value_error(self):
        state = {"calls": 0}

        @retry(times=3)
        def unstable():
            state["calls"] += 1
            if state["calls"] < 3:
                raise ValueError("temporary")
            return "done"

        self.assertEqual(unstable(), "done")
        self.assertEqual(state["calls"], 3)

    def test_retry_rejects_zero_attempts(self):
        with self.assertRaises(ValueError):
            retry(times=0)


if __name__ == "__main__":
    unittest.main()
