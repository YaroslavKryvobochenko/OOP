"""Тести до задачі 1.1."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Point
шлях = Path(__file__).parent / "1.1 Point.py"

специфікація = importlib.util.spec_from_file_location(
    "point_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Point = модуль.Point


class TestPoint(unittest.TestCase):
    """Тести класу Point."""

    def test_create_point(self):
        """Перевірка створення точки."""
        точка = Point(2, 5)

        self.assertEqual((точка.x, точка.y), (2, 5))

    def test_distance(self):
        """Перевірка відстані між точками."""
        точка1 = Point(0, 0)
        точка2 = Point(3, 4)

        self.assertEqual(точка1.distance_to(точка2), 5)

    def test_move(self):
        """Перевірка переміщення точки."""
        точка = Point(1, 2)
        точка.move(3, 4)

        self.assertEqual((точка.x, точка.y), (4, 6))

    def test_is_origin(self):
        """Перевірка початку координат."""
        точка = Point(0, 0)

        self.assertTrue(точка.is_origin())

    def test_not_origin(self):
        """Перевірка точки поза початком координат."""
        точка = Point(2, 3)

        self.assertFalse(точка.is_origin())


if __name__ == "__main__":
    unittest.main()
