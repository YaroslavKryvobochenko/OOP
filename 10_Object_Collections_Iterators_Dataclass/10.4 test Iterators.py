import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.4 Iterators.py"

специфікація = importlib.util.spec_from_file_location(
    "iterators_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Fibonacci = модуль.Fibonacci
Countdown = модуль.Countdown


class TestIterators(unittest.TestCase):

    def test_fibonacci_values(self):
        self.assertEqual(
            list(Fibonacci(7)),
            [0, 1, 1, 2, 3, 5, 8]
        )

    def test_fibonacci_is_exhausted(self):
        iterator = Fibonacci(3)

        self.assertEqual(list(iterator), [0, 1, 1])
        self.assertEqual(list(iterator), [])

    def test_empty_fibonacci(self):
        self.assertEqual(list(Fibonacci(0)), [])

    def test_countdown_values(self):
        self.assertEqual(list(Countdown(4)), [4, 3, 2, 1])

    def test_countdown_is_repeatable(self):
        countdown = Countdown(3)

        self.assertEqual(list(countdown), [3, 2, 1])
        self.assertEqual(list(countdown), [3, 2, 1])

    def test_invalid_count(self):
        with self.assertRaises(ValueError):
            Fibonacci(-1)


if __name__ == "__main__":
    unittest.main()
