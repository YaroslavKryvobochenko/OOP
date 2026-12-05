
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.10 Store.py"

spec = importlib.util.spec_from_file_location("store", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestStore(unittest.TestCase):
    """Перевіряє роботу магазину."""

    def setUp(self):
        self.book = module.ProductFactory.create(
            "book", "Python", 100
        )

        self.phone = module.ProductFactory.create(
            "electronics", "Phone", 1000
        )

        self.cart = module.Cart()
        self.logger = module.CartLogger()
        self.cart.attach(self.logger)

    def test_product_factory(self):
        self.assertAlmostEqual(self.book.total_price(), 107)
        self.assertAlmostEqual(self.phone.total_price(), 1200)

    def test_cart_observer(self):
        self.cart.add(self.book)
        self.assertEqual(
            self.logger.events,
            ["Додано: Python"]
        )

    def test_discount(self):
        self.cart.add(self.book)

        shopping_cart = module.ShoppingCart(self.cart)
        shopping_cart.set_strategy(module.TenPercentDiscount())

        self.assertAlmostEqual(shopping_cart.total(), 96.3)

    def test_gift_wrapping(self):
        self.cart.add(self.book)

        shopping_cart = module.ShoppingCart(self.cart)
        gift_cart = module.GiftWrapping(shopping_cart)

        self.assertAlmostEqual(gift_cart.total(), 157)

    def test_add_command_undo_redo(self):
        history = module.History()
        command = module.AddProductCommand(self.cart, self.book)

        history.execute(command)
        self.assertEqual(len(self.cart.products), 1)

        history.undo()
        self.assertEqual(len(self.cart.products), 0)

        history.redo()
        self.assertEqual(len(self.cart.products), 1)

    def test_remove_command(self):
        self.cart.add(self.book)

        history = module.History()
        command = module.RemoveProductCommand(self.cart, self.book)

        history.execute(command)
        self.assertEqual(len(self.cart.products), 0)

        history.undo()
        self.assertEqual(len(self.cart.products), 1)

    def test_unknown_product(self):
        with self.assertRaises(ValueError):
            module.ProductFactory.create("unknown", "Item", 100)


if __name__ == "__main__":
    unittest.main()
