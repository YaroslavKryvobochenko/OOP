import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.10 Inventory.py"

специфікація = importlib.util.spec_from_file_location(
    "inventory_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Item = модуль.Item
Weapon = модуль.Weapon
Potion = модуль.Potion
Armor = модуль.Armor
Inventory = модуль.Inventory


class TestInventory(unittest.TestCase):
    def test_add_item(self):
        inventory = Inventory()
        inventory.add(Weapon("Меч", 5, 50))

        self.assertEqual(len(inventory.items), 1)

    def test_total_weight(self):
        inventory = Inventory()
        inventory.add(Weapon("Меч", 5, 50))
        inventory.add(Potion("Зілля", 1, 30))

        self.assertEqual(inventory.total_weight(), 6)

    def test_of_type(self):
        inventory = Inventory()
        inventory.add(Weapon("Меч", 5, 50))
        inventory.add(Potion("Зілля", 1, 30))
        inventory.add(Armor("Щит", 8, 40))

        weapons = inventory.of_type(Weapon)

        self.assertEqual(len(weapons), 1)
        self.assertIsInstance(weapons[0], Weapon)

    def test_strongest_weapon(self):
        inventory = Inventory()
        inventory.add(Weapon("Меч", 5, 50))
        inventory.add(Weapon("Сокира", 6, 70))

        self.assertEqual(
            inventory.strongest_weapon().name,
            "Сокира"
        )

    def test_no_weapons(self):
        inventory = Inventory()
        inventory.add(Potion("Зілля", 1, 30))

        self.assertIsNone(inventory.strongest_weapon())

    def test_invalid_item(self):
        inventory = Inventory()

        with self.assertRaises(TypeError):
            inventory.add("не предмет")

    def test_inheritance(self):
        weapon = Weapon("Меч", 5, 50)
        self.assertIsInstance(weapon, Item)


if __name__ == "__main__":
    unittest.main()
