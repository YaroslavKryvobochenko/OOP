import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.10 Inventory.py"

специфікація = importlib.util.spec_from_file_location(
    "inventory_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Inventory = модуль.Inventory


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory({
            "A101": 10,
            "B202": 5
        })

    def test_get_item(self):
        self.assertEqual(self.inventory["A101"], 10)

    def test_set_item(self):
        self.inventory["C303"] = 7

        self.assertEqual(self.inventory["C303"], 7)

    def test_total(self):
        self.assertEqual(self.inventory.total(), 15)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            self.inventory["A101"] = -5

    def test_get_method(self):
        self.assertEqual(self.inventory.get("A101"), 10)
        self.assertIsNone(self.inventory.get("UNKNOWN"))

    def test_pop_method(self):
        result = self.inventory.pop("A101")

        self.assertEqual(result, 10)
        self.assertNotIn("A101", self.inventory)

    def test_update_method(self):
        self.inventory.update({"C303": 20})

        self.assertEqual(self.inventory["C303"], 20)

    def test_items_method(self):
        self.assertEqual(
            dict(self.inventory.items()),
            {"A101": 10, "B202": 5}
        )

    def test_equality(self):
        other = Inventory({
            "A101": 10,
            "B202": 5
        })

        self.assertEqual(self.inventory, other)

    def test_delete_item(self):
        del self.inventory["A101"]

        self.assertNotIn("A101", self.inventory)


if __name__ == "__main__":
    unittest.main()
