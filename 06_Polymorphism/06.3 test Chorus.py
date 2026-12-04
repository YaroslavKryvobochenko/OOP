import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.3 Chorus.py"

специфікація = importlib.util.spec_from_file_location(
    "chorus_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Duck = модуль.Duck
Robot = модуль.Robot
Person = модуль.Person
chorus = модуль.chorus


class TestChorus(unittest.TestCase):
    def test_duck_quote(self):
        self.assertEqual(Duck().quote(), "Кря-кря!")

    def test_robot_quote(self):
        self.assertEqual(Robot().quote(), "Біп-біп!")

    def test_person_quote(self):
        self.assertEqual(Person().quote(), "Привіт!")

    def test_different_objects(self):
        objects = [Duck(), Robot(), Person()]
        self.assertEqual(len(chorus(objects)), 3)

    def test_object_without_quote(self):
        objects = [Duck(), "текст", 123]
        self.assertEqual(chorus(objects), ["Кря-кря!"])

    def test_empty_list(self):
        self.assertEqual(chorus([]), [])


if __name__ == "__main__":
    unittest.main()
