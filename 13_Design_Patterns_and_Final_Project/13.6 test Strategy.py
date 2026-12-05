
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.6 Strategy.py"

spec = importlib.util.spec_from_file_location("strategy", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestStrategy(unittest.TestCase):
    """Перевіряє алгоритми сортування."""

    def setUp(self):
        self.numbers = [5, 2, 8, 1, 3]
        self.expected = [1, 2, 3, 5, 8]

    def test_bubble_sort(self):
        sorter = module.Sorter(module.BubbleSort())
        self.assertEqual(sorter.sort(self.numbers), self.expected)

    def test_insertion_sort(self):
        sorter = module.Sorter(module.InsertionSort())
        self.assertEqual(sorter.sort(self.numbers), self.expected)

    def test_merge_sort(self):
        sorter = module.Sorter(module.MergeSort())
        self.assertEqual(sorter.sort(self.numbers), self.expected)

    def test_change_strategy(self):
        sorter = module.Sorter(module.BubbleSort())
        sorter.set_strategy(module.MergeSort())
        self.assertEqual(sorter.sort(self.numbers), self.expected)

    def test_counting_strategy(self):
        strategy = module.CountingSort()
        self.assertEqual(strategy.sort(self.numbers), self.expected)
        self.assertEqual(strategy.comparisons, 10)


if __name__ == "__main__":
    unittest.main()
