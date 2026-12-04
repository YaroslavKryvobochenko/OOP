import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.8 TypedList.py"

специфікація = importlib.util.spec_from_file_location(
    "typed_list_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

largest = модуль.largest
Product = модуль.Product
TypedList = модуль.TypedList


class TestTypedList(unittest.TestCase):
    def test_largest_numbers(self):
        self.assertEqual(largest([2, 8, 4]), 8)

    def test_largest_strings(self):
        self.assertEqual(largest(["яблуко", "груша"]), "груша")

    def test_largest_products(self):
        products = [
            Product("Телефон", 15000),
            Product("Ноутбук", 30000)
        ]

        self.assertEqual(largest(products).name, "Ноутбук")

    def test_empty_list(self):
        self.assertIsNone(largest([]))

    def test_typed_list(self):
        names = TypedList(str)
        names.add("Іван")

        self.assertEqual(names[0], "Іван")
        self.assertEqual(len(names), 1)

    def test_wrong_type(self):
        numbers = TypedList(int)

        with self.assertRaises(TypeError):
            numbers.add("текст")


if __name__ == "__main__":
    unittest.main()
