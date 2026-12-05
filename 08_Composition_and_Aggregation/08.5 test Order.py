import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.5 Order.py"

специфікація = importlib.util.spec_from_file_location(
    "order_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Order = модуль.Order


class TestOrder(unittest.TestCase):

    def setUp(self):
        self.order = Order()

    def test_add_product(self):
        self.order.add("Книга", 2)

        self.assertEqual(self.order.total(), 2)

    def test_merge_same_products(self):
        self.order.add("Книга", 2)
        self.order.add("Книга", 3)

        self.assertEqual(self.order.total(), 5)
        self.assertEqual(self.order.lines()[0].qty, 5)

    def test_different_products(self):
        self.order.add("Книга", 2)
        self.order.add("Зошит", 3)

        self.assertEqual(len(self.order.lines()), 2)

    def test_empty_order(self):
        self.assertEqual(self.order.total(), 0)
        self.assertEqual(self.order.lines(), ())

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            self.order.add("Книга", 0)

    def test_lines_do_not_change_order(self):
        self.order.add("Книга", 2)

        lines = self.order.lines()

        with self.assertRaises(AttributeError):
            lines[0].qty = 100

        self.assertEqual(self.order.lines()[0].qty, 2)


if __name__ == "__main__":
    unittest.main()
