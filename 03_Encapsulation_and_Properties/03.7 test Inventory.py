import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.7 Inventory.py"

специфікація = importlib.util.spec_from_file_location(
    "inventory", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Inventory = модуль.Inventory


class TestInventory(unittest.TestCase):

    def test_add(self):
        склад = Inventory()
        склад.add("Яблука", 10)

        self.assertEqual(склад.quantity("Яблука"), 10)

    def test_remove(self):
        склад = Inventory()
        склад.add("Груші", 10)
        склад.remove("Груші", 3)

        self.assertEqual(склад.quantity("Груші"), 7)

    def test_remove_too_many(self):
        склад = Inventory()
        склад.add("Яблука", 5)

        with self.assertRaises(ValueError):
            склад.remove("Яблука", 10)

    def test_items_copy(self):
        склад = Inventory()
        склад.add("Яблука", 5)

        товари = склад.items()
        товари["Яблука"] = 100

        self.assertEqual(склад.quantity("Яблука"), 5)

    def test_invalid_quantity(self):
        склад = Inventory()

        with self.assertRaises(ValueError):
            склад.add("Яблука", 0)


if __name__ == "__main__":
    unittest.main()
