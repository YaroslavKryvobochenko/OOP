import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.7 Money.py"
специфікація = importlib.util.spec_from_file_location("money", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Money = модуль.Money


class TestMoney(unittest.TestCase):

    def test_from_float(self):
        гроші = Money.from_float(12.50)
        self.assertEqual(гроші.kopecks, 1250)

    def test_from_string(self):
        гроші = Money.from_string("15.75")
        self.assertEqual(гроші.kopecks, 1575)

    def test_to_float(self):
        гроші = Money(2500)
        self.assertEqual(гроші.to_float(), 25.0)

    def test_string_format(self):
        гроші = Money(1250)
        self.assertEqual(str(гроші), "12.50 грн")

    def test_invalid_string(self):
        with self.assertRaises(ValueError):
            Money.from_string("abc")


if __name__ == "__main__":
    unittest.main()
