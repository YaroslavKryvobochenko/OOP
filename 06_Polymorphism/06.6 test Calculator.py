import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.6 Calculator.py"

специфікація = importlib.util.spec_from_file_location(
    "calculator_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

describe = модуль.describe
Calculator = модуль.Calculator


class TestCalculator(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(describe(10), "Ціле число: 10")

    def test_string(self):
        self.assertEqual(describe("Привіт"), "Рядок: Привіт")

    def test_list(self):
        self.assertEqual(describe([1, 2]), "Список з 2 елементів")

    def test_dictionary(self):
        self.assertEqual(describe({"a": 1}), "Словник з 1 елементів")

    def test_unknown_type(self):
        self.assertEqual(describe(None), "Невідомий тип: None")

    def test_add_numbers(self):
        calculator = Calculator()
        self.assertEqual(calculator.add(2, 3, 5), 10)

    def test_add_strings(self):
        calculator = Calculator()
        self.assertEqual(calculator.add("Добрий ", "день"), "Добрий день")

    def test_empty_add(self):
        self.assertEqual(Calculator().add(), 0)


if __name__ == "__main__":
    unittest.main()
