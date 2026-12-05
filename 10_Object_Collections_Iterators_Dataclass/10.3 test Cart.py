import importlib.util
from pathlib import Path
import unittest
from dataclasses import dataclass

шлях = Path(__file__).parent / "10.3 Cart.py"

специфікація = importlib.util.spec_from_file_location(
    "cart_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Cart = модуль.Cart


class TestCart(unittest.TestCase):

    def test_add_item(self):
        cart = Cart()
        cart.add("Хліб", 30, 2)

        self.assertEqual(len(cart.items), 1)

    def test_total(self):
        cart = Cart()
        cart.add("Хліб", 30, 2)
        cart.add("Молоко", 40, 1)

        self.assertEqual(cart.total(), 100)

    def test_empty_cart(self):
        cart = Cart()

        self.assertEqual(cart.total(), 0)

    def test_independent_lists(self):
        first = Cart()
        second = Cart()

        first.add("Хліб", 30, 1)

        self.assertEqual(len(first.items), 1)
        self.assertEqual(len(second.items), 0)

    def test_invalid_quantity(self):
        cart = Cart()

        with self.assertRaises(ValueError):
            cart.add("Хліб", 30, 0)

    def test_mutable_default_is_forbidden(self):
        with self.assertRaises(ValueError):
            @dataclass
            class BadCart:
                items: list = []


if __name__ == "__main__":
    unittest.main()
