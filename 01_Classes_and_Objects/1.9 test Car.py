"""Тести до задачі 1.9."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Car
шлях = Path(__file__).parent / "1.9 Car.py"

специфікація = importlib.util.spec_from_file_location(
    "car_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Car = модуль.Car


class TestCar(unittest.TestCase):
    """Тести класу Car."""

    def test_refuel(self):
        """Перевірка заправки."""
        авто = Car("Toyota", 50, 10, 5)
        авто.refuel(10)

        self.assertEqual(авто.fuel, 20)

    def test_not_overfill(self):
        """Перевірка обмеження об'єму бака."""
        авто = Car("Toyota", 50, 40, 5)
        авто.refuel(20)

        self.assertEqual(авто.fuel, 50)

    def test_drive(self):
        """Перевірка поїздки."""
        авто = Car("Toyota", 50, 20, 10)
        відстань = авто.drive(100)

        self.assertEqual(відстань, 100)
        self.assertEqual(авто.fuel, 10)

    def test_limited_fuel(self):
        """Перевірка поїздки з обмеженим пальним."""
        авто = Car("Toyota", 50, 5, 10)

        self.assertEqual(авто.drive(100), 50)
        self.assertEqual(авто.fuel, 0)

    def test_range_left(self):
        """Перевірка запасу ходу."""
        авто = Car("Toyota", 50, 20, 10)

        self.assertEqual(авто.range_left(), 200)


if __name__ == "__main__":
    unittest.main()
