import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.8 Interval.py"

специфікація = importlib.util.spec_from_file_location(
    "interval_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Interval = модуль.Interval
InvariantError = модуль.InvariantError


class TestInterval(unittest.TestCase):

    def test_create_interval(self):
        interval = Interval(2, 8)

        self.assertEqual(interval.lo, 2)
        self.assertEqual(interval.hi, 8)

    def test_shift(self):
        interval = Interval(2, 8)
        interval.shift(3)

        self.assertEqual(interval.lo, 5)
        self.assertEqual(interval.hi, 11)

    def test_widen(self):
        interval = Interval(2, 8)
        interval.widen(2)

        self.assertEqual(interval.lo, 0)
        self.assertEqual(interval.hi, 10)

    def test_set_lo(self):
        interval = Interval(2, 8)
        interval.set_lo(5)

        self.assertEqual(interval.lo, 5)

    def test_invalid_interval(self):
        with self.assertRaises(InvariantError):
            Interval(10, 5)

    def test_invalid_change_does_not_modify_object(self):
        interval = Interval(2, 8)

        with self.assertRaises(InvariantError):
            interval.set_lo(10)

        self.assertEqual(interval.lo, 2)
        self.assertEqual(interval.hi, 8)


if __name__ == "__main__":
    unittest.main()
