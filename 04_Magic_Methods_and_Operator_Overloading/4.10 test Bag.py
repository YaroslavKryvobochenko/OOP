import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.10 Bag.py"
специфікація = importlib.util.spec_from_file_location("bag_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Bag = модуль.Bag


class TestBag(unittest.TestCase):

    def test_get_and_set(self):
        bag = Bag()

        bag["apple"] = 3

        self.assertEqual(bag["apple"], 3)
        self.assertEqual(bag["orange"], 0)

    def test_length_and_contains(self):
        bag = Bag({"apple": 2, "banana": 3})

        self.assertEqual(len(bag), 5)
        self.assertIn("apple", bag)
        self.assertNotIn("orange", bag)

    def test_addition(self):
        a = Bag({"apple": 2})
        b = Bag({"apple": 1, "banana": 2})

        result = a + b

        self.assertEqual(result, Bag({"apple": 3, "banana": 2}))
        self.assertEqual(a["apple"], 2)

    def test_iteration(self):
        bag = Bag({"apple": 2, "banana": 1})

        self.assertEqual(list(bag), ["apple", "apple", "banana"])

    def test_invalid_quantity(self):
        bag = Bag()

        with self.assertRaises(ValueError):
            bag["apple"] = -1


if __name__ == "__main__":
    unittest.main()
