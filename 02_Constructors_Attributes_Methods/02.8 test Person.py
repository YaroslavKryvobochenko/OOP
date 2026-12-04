import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.8 Person.py"
специфікація = importlib.util.spec_from_file_location("person", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Person = модуль.Person


class TestPerson(unittest.TestCase):

    def test_full_name(self):
        людина = Person("Іван", "Коваль")
        self.assertEqual(людина.full_name(), "Іван Коваль")

    def test_from_full_name(self):
        людина = Person.from_full_name("Олена Петренко")
        self.assertEqual(людина.first_name, "Олена")
        self.assertEqual(людина.last_name, "Петренко")

    def test_initials(self):
        людина = Person("Іван", "Коваль")
        self.assertEqual(людина.initials(), "І.К.")

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Person.from_full_name("Іван")


if __name__ == "__main__":
    unittest.main()
