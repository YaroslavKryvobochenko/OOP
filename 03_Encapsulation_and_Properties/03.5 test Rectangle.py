import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.5 Rectangle.py"

специфікація = importlib.util.spec_from_file_location(
    "rectangle", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Rectangle = модуль.Rectangle


class TestRectangle(unittest.TestCase):

    def test_area(self):
        прямокутник = Rectangle(5, 10)

        self.assertEqual(прямокутник.area, 50)

    def test_perimeter(self):
        прямокутник = Rectangle(5, 10)

        self.assertEqual(прямокутник.perimeter, 30)

    def test_change_width(self):
        прямокутник = Rectangle(5, 10)
        прямокутник.width = 8

        self.assertEqual(прямокутник.width, 8)

    def test_invalid_width(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 10)

    def test_invalid_height(self):
        прямокутник = Rectangle(5, 10)

        with self.assertRaises(ValueError):
            прямокутник.height = -2


if __name__ == "__main__":
    unittest.main()
