import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.10 Battle.py"

специфікація = importlib.util.spec_from_file_location(
    "battle_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Character = модуль.Character
Warrior = модуль.Warrior
Mage = модуль.Mage
Archer = модуль.Archer
battle = модуль.battle


class TestBattle(unittest.TestCase):
    def test_warrior_attack(self):
        warrior = Warrior("Воїн", 10)
        self.assertEqual(warrior.attack(), 10)

    def test_mage_mana(self):
        mage = Mage("Маг", 20, 1)

        self.assertEqual(mage.attack(), 20)
        self.assertEqual(mage.mana, 0)
        self.assertEqual(mage.attack(), 1)

    def test_archer_hit(self):
        archer = Archer("Лучник", 15, lambda: 6)
        self.assertEqual(archer.attack(), 15)

    def test_archer_miss(self):
        archer = Archer("Лучник", 15, lambda: 1)
        self.assertEqual(archer.attack(), 0)

    def test_battle(self):
        team = [
            Warrior("Воїн", 10),
            Mage("Маг", 20, 2)
        ]

        self.assertEqual(battle(team, 50), 2)

    def test_enemy_already_defeated(self):
        self.assertEqual(battle([Warrior("Воїн", 10)], 0), 0)

    def test_empty_team(self):
        with self.assertRaises(ValueError):
            battle([], 100)

    def test_inheritance(self):
        warrior = Warrior("Воїн", 10)
        self.assertIsInstance(warrior, Character)


if __name__ == "__main__":
    unittest.main()
