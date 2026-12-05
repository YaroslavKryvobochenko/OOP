import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.6 SortedList.py"

специфікація = importlib.util.spec_from_file_location(
    "sorted_list_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

SortedList = модуль.SortedList


class TestSortedList(unittest.TestCase):

    def test_initial_sorting(self):
        numbers = SortedList([5, 1, 3])

        self.assertEqual(list(numbers), [1, 3, 5])

    def test_add(self):
        numbers = SortedList([1, 3, 5])
        numbers.add(2)

        self.assertEqual(list(numbers), [1, 2, 3, 5])

    def test_remove(self):
        numbers = SortedList([1, 2, 3])
        numbers.remove(2)

        self.assertEqual(list(numbers), [1, 3])

    def test_remove_missing(self):
        numbers = SortedList([1, 2])

        with self.assertRaises(ValueError):
            numbers.remove(5)

    def test_contains(self):
        numbers = SortedList([1, 2, 3])

        self.assertIn(2, numbers)
        self.assertNotIn(5, numbers)

    def test_length_and_index(self):
        numbers = SortedList([4, 2, 1])

        self.assertEqual(len(numbers), 3)
        self.assertEqual(numbers[0], 1)
        self.assertEqual(numbers[-1], 4)

    def test_empty_list(self):
        numbers = SortedList()

        self.assertEqual(len(numbers), 0)


if __name__ == "__main__":
    unittest.main()
