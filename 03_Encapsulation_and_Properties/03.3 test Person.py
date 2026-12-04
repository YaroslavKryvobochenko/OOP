import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.3 Person.py"

специфікація = importlib.util.spec_from_file_location(
    "person", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Person = модуль.Person


class TestPerson(unittest.TestCase):

    def test_name(self):
        людина = Person(" Іван ", 20)

        self.assertEqual(людина.name, "Іван")

    def test_age(self):
        людина = Person("Олена", 25)

        self.assertEqual(людина.age, 25)

    def test_is_adult(self):
        людина = Person("Петро", 20)

        self.assertTrue(людина.is_adult)

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Person("   ", 20)

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            Person("Іван", 160)


if __name__ == "__main__":
    unittest.main()
