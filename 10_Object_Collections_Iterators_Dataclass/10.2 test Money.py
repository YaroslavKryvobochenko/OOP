import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.2 Money.py"

специфікація = importlib.util.spec_from_file_location(
    "money_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Money = модуль.Money


class TestMoney(unittest.TestCase):

    def test_create_money(self):
        money = Money(100)

        self.assertEqual(money.amount, 100)
        self.assertEqual(money.currency, "UAH")

    def test_add(self):
        result = Money(100).add(Money(50))

        self.assertEqual(result, Money(150))

    def test_different_currencies(self):
        with self.assertRaises(ValueError):
            Money(100, "UAH").add(Money(50, "USD"))

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            Money(float("nan"))

    def test_frozen_object(self):
        money = Money(100)

        with self.assertRaises(AttributeError):
            money.amount = 200

    def test_hashable(self):
        first = Money(100)
        second = Money(100)

        self.assertEqual(len({first, second}), 1)
        self.assertEqual({first: "сума"}[second], "сума")


if __name__ == "__main__":
    unittest.main()
