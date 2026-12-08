from pathlib import Path
import subprocess
import sys
import unittest

from calculator import add, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(2, 3), -1)


class CalculatorCLITests(unittest.TestCase):
    def run_calculator(self, *args):
        script = Path(__file__).with_name("calculator.py")
        return subprocess.run(
            [sys.executable, str(script), *args], capture_output=True, text=True
        )

    def test_valid_operations(self):
        for operation, expected in (("add", "5\n"), ("subtract", "-1\n")):
            with self.subTest(operation=operation):
                result = self.run_calculator(operation, "2", "3")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected)

    def test_invalid_arguments(self):
        cases = (
            (("multiply", "2", "3"), "invalid choice"),
            (("add", "two", "3"), "invalid int value"),
            (("subtract", "2"), "required"),
            (("add", "2", "3", "4"), "unrecognized arguments"),
        )
        for args, message in cases:
            with self.subTest(args=args):
                result = self.run_calculator(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("usage:", result.stderr)
                self.assertIn(message, result.stderr)
