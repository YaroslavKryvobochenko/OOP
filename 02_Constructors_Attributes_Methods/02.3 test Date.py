import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.3 Date.py"
специфікація = importlib.util.spec_from_file_location("date_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Date = модуль.Date


class TestDate(unittest.TestCase):

    def test_from_string(self):
        дата = Date.from_string("2024-05-15")
        self.assertEqual(дата.year, 2024)
        self.assertEqual(дата.month, 5)
        self.assertEqual(дата.day, 15)

    def test_leap_year(self):
        self.assertTrue(Date.is_leap(2024))
        self.assertFalse(Date.is_leap(2023))

    def test_days_in_february(self):
        дата = Date(2024, 2, 10)
        self.assertEqual(дата.days_in_month(), 29)

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            Date(2024, 2, 30)


if __name__ == "__main__":
    unittest.main()
