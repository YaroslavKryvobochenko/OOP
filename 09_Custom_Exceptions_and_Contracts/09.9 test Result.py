import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.9 Result.py"

специфікація = importlib.util.spec_from_file_location(
    "result_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Result = модуль.Result
ResultError = модуль.ResultError
safe_div = модуль.safe_div
parse_int = модуль.parse_int


class TestResult(unittest.TestCase):

    def test_ok_result(self):
        result = Result.ok(10)

        self.assertTrue(result.is_ok())
        self.assertEqual(result.unwrap(), 10)

    def test_error_result(self):
        result = Result.err("Помилка")

        self.assertFalse(result.is_ok())
        self.assertEqual(result.unwrap_or(0), 0)

    def test_unwrap_error(self):
        result = Result.err("Помилка")

        with self.assertRaises(ResultError):
            result.unwrap()

    def test_map(self):
        result = Result.ok(5).map(lambda x: x * 2)

        self.assertEqual(result.unwrap(), 10)

    def test_map_error(self):
        result = Result.err("Помилка").map(lambda x: x * 2)

        self.assertFalse(result.is_ok())

    def test_safe_div(self):
        self.assertEqual(safe_div(10, 2).unwrap(), 5)

        result = safe_div(10, 0)
        self.assertFalse(result.is_ok())

    def test_parse_int(self):
        self.assertEqual(parse_int("123").unwrap(), 123)

        result = parse_int("abc")
        self.assertFalse(result.is_ok())


if __name__ == "__main__":
    unittest.main()
