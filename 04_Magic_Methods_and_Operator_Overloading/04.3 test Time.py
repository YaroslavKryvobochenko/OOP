import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.3 Time.py"
специфікація = importlib.util.spec_from_file_location("time_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Time = модуль.Time


class TestTime(unittest.TestCase):

    def test_normalization(self):
        a = Time(1, 70, 80)

        self.assertEqual(str(a), "02:11:20")

    def test_addition(self):
        a = Time(1, 20, 30)
        b = Time(0, 40, 40)

        self.assertEqual(str(a + b), "02:01:10")
        self.assertEqual(str(a), "01:20:30")

    def test_subtraction(self):
        a = Time(2, 0, 0)
        b = Time(1, 30, 0)

        self.assertEqual(str(a - b), "00:30:00")

        with self.assertRaises(ValueError):
            b - a

    def test_comparison_and_hash(self):
        a = Time(1, 0, 0)
        b = Time(2, 0, 0)

        self.assertTrue(a < b)
        self.assertEqual(hash(a), hash(Time(1, 0, 0)))


if __name__ == "__main__":
    unittest.main()
