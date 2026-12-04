"""Тести до задачі 1.1."""

import unittest

from ch01_classes.point import Point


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


if __name__ == "__main__":
    unittest.main()
