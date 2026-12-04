"""Тести до задачі 1.2."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Rectangle
шлях = Path(__file__).parent / "1.2 Rectangle.py"

специфікація = importlib.util.spec_from_file_location(
    "rectangle_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Rectangle = модуль.Rectangle


class TestRectangle(unittest.TestCase):
    """Тести класу Rectangle."""

    def test_area(self):
        """Перевірка площі."""
        прямокутник = Rectangle(5, 4)

        self.assertEqual(прямокутник.area(), 20)

    def test_perimeter(self):
        """Перевірка периметра."""
        прямокутник = Rectangle(5, 4)

        self.assertEqual(прямокутник.perimeter(), 18)

    def test_square(self):
        """Перевірка квадрата."""
        квадрат = Rectangle(5, 5)

        self.assertTrue(квадрат.is_square())

    def test_not_square(self):
        """Перевірка звичайного прямокутника."""
        прямокутник = Rectangle(5, 3)

        self.assertFalse(прямокутник.is_square())


if __name__ == "__main__":
    unittest.main()
