import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.9 Money.py"
специфікація = importlib.util.spec_from_file_location("money_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Money = модуль.Money


class TestMoney(unittest.TestCase):

    def test_addition(self):
        a = Money(1000)
        b = Money(500)

        self.assertEqual(a + b, Money(1500))
        self.assertEqual(a, Money(1000))

    def test_multiplication(self):
        a = Money(1000)

        self.assertEqual(a * 2, Money(2000))
        self.assertEqual(2 * a, Money(2000))

    def test_sum(self):
        values = [Money(100), Money(200), Money(300)]

        self.assertEqual(sum(values), Money(600))

    def test_different_currency(self):
        a = Money(1000, "UAH")
        b = Money(1000, "USD")

        with self.assertRaises(ValueError):
            a + b

    def test_bool(self):
        self.assertTrue(bool(Money(100)))
        self.assertFalse(bool(Money(0)))


if __name__ == "__main__":
    unittest.main()
