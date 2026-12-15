"""Интеграционные тесты CLI и файловых сценариев."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import os
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

from recipecli.cli import (
    EXIT_FORMAT_ERROR, EXIT_INPUT_ERROR, EXIT_OK, build_operations,
    load_data, mode_analyze, mode_process, mode_stats, run_application,
)


def args_for(input_path, output_path, mode="process", **kwargs):
    """Создаёт набор аргументов для интеграционного теста."""
    values = {
        "input": str(input_path), "output": str(output_path),
        "mode": mode, "verbose": False, "thickness": None,
        "sauce": None, "temperature": None,
    }
    values.update(kwargs)
    return Namespace(**values)


class TestCli(unittest.TestCase):
    """Проверяет режимы CLI и файловые ошибки."""

    def test_load_data(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.txt"
            path.write_text("tomato\npotato\n", encoding="utf-8")
            self.assertEqual(load_data(path), ["tomato", "potato"])

    def test_load_data_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "empty.txt"
            path.write_text("", encoding="utf-8")
            self.assertEqual(load_data(path), [])

    def test_load_data_rejects_multiple_values_per_line(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.txt"
            path.write_text("tomato,potato\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_data(path)

    def test_process_mode_and_output(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base / "input.txt"
            output = base / "nested" / "output.txt"
            source.write_text("tomato\n", encoding="utf-8")
            with patch("recipecli.cli.Path.cwd", return_value=base):
                with patch("recipecli.cli.configure_logging"):
                    code = run_application(args_for(
                        source, output, thickness=3
                    ))
            self.assertEqual(code, EXIT_OK)
            self.assertEqual(output.read_text(encoding="utf-8"), "tomato_sliced_3mm\n")

    def test_analyze_mode(self):
        args = args_for("unused.txt", "unused-out.txt", mode="analyze", sauce="pesto")
        result, history = mode_analyze(["tomato"], args)
        self.assertEqual(result, ["tomato_in_pesto"])
        self.assertEqual(history, ["marinator(pesto)"])

    def test_stats_mode(self):
        self.assertEqual(mode_stats(["tomato", "pea"])["Количество ингредиентов"], 2)
        self.assertEqual(mode_stats(["tomato", "pea"])["Количество уникальных"], 2)

    def test_no_filters_returns_unchanged_data(self):
        args = args_for("unused", "unused")
        self.assertEqual(mode_process(["tomato"], args), ["tomato"])

    def test_missing_file_exit_code(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            with patch("recipecli.cli.configure_logging"):
                code = run_application(args_for(base / "missing.txt", base / "out.txt"))
            self.assertEqual(code, EXIT_INPUT_ERROR)

    def test_directory_input_exit_code(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            with patch("recipecli.cli.configure_logging"):
                code = run_application(args_for(base, base / "out.txt"))
            self.assertEqual(code, EXIT_INPUT_ERROR)

    def test_write_permission_error_exit_code(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base / "input.txt"
            source.write_text("tomato\n", encoding="utf-8")
            with patch("recipecli.cli.configure_logging"):
                with patch("recipecli.cli.save_data", side_effect=PermissionError):
                    code = run_application(args_for(source, base / "out.txt", thickness=2))
            self.assertEqual(code, 2)

    def test_invalid_format_exit_code(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base / "invalid.txt"
            source.write_text("tomato;potato\n", encoding="utf-8")
            with patch("recipecli.cli.configure_logging"):
                code = run_application(args_for(source, base / "out.txt"))
            self.assertEqual(code, EXIT_FORMAT_ERROR)


if __name__ == "__main__":
    unittest.main()
