import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.8 Countdown.py"

специфікація = importlib.util.spec_from_file_location(
    "countdown_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Countdown = модуль.Countdown


class TestCountdown(unittest.TestCase):

    def test_iteration(self):
        countdown = Countdown(5)

        self.assertEqual(list(countdown), [5, 4, 3, 2, 1])

    def test_length(self):
        self.assertEqual(len(Countdown(3)), 3)

    def test_contains(self):
        countdown = Countdown(5)

        self.assertIn(3, countdown)
        self.assertNotIn(8, countdown)

    def test_index_and_count(self):
        countdown = Countdown(5)

        self.assertEqual(countdown.index(3), 2)
        self.assertEqual(countdown.count(3), 1)

    def test_empty_countdown(self):
        self.assertEqual(list(Countdown(0)), [])

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            Countdown(-1)


if __name__ == "__main__":
    unittest.main()
