import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.8 Entity.py"

специфікація = importlib.util.spec_from_file_location(
    "entity_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Health = модуль.Health
Attacker = модуль.Attacker
Orc = модуль.Orc
Tower = модуль.Tower
Rock = модуль.Rock
attack = модуль.attack


class TestEntity(unittest.TestCase):

    def test_orc_components(self):
        orc = Orc()

        self.assertTrue(orc.has_component(Health))
        self.assertTrue(orc.has_component(Attacker))

    def test_rock_has_only_health(self):
        rock = Rock()

        self.assertTrue(rock.has_component(Health))
        self.assertFalse(rock.has_component(Attacker))

    def test_attack(self):
        orc = Orc()
        tower = Tower()

        attack(orc, tower)

        self.assertEqual(tower._get_component(Health).value, 180)

    def test_attack_without_attacker(self):
        rock = Rock()
        tower = Tower()

        with self.assertRaises(TypeError):
            attack(rock, tower)

    def test_target_without_health(self):
        orc = Orc()

        with self.assertRaises(TypeError):
            attack(orc, object())

    def test_invalid_damage(self):
        with self.assertRaises(ValueError):
            Attacker(0)


if __name__ == "__main__":
    unittest.main()
