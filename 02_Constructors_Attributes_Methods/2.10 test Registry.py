import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.10 Registry.py"
специфікація = importlib.util.spec_from_file_location("registry", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Registry = модуль.Registry


class TestRegistry(unittest.TestCase):

    def setUp(self):
        Registry.clear()

    def test_add_objects(self):
        Registry("Іван")
        Registry("Олена")

        self.assertEqual(len(Registry.all()), 2)

    def test_find(self):
        Registry("Іван")
        Registry("Олена")
        Registry("Іван")

        результат = Registry.find("Іван")

        self.assertEqual(len(результат), 2)

    def test_find_missing(self):
        Registry("Олена")

        self.assertEqual(Registry.find("Петро"), [])

    def test_clear(self):
        Registry("Іван")
        Registry("Олена")

        Registry.clear()

        self.assertEqual(Registry.all(), [])


if __name__ == "__main__":
    unittest.main()
