import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.4 Shape.py"

специфікація = importlib.util.spec_from_file_location(
    "shape_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Shape = модуль.Shape
Rectangle = модуль.Rectangle
Square = модуль.Square


class TestShape(unittest.TestCase):
    def test_rectangle_area(self):
        rectangle = Rectangle(5, 3)
        self.assertEqual(rectangle.area(), 15)

    def test_square_area(self):
        square = Square(4)
        self.assertEqual(square.area(), 16)

    def test_square_sides(self):
        square = Square(4)
        self.assertEqual(square.width, square.height)

    def test_inheritance(self):
        square = Square(4)
        self.assertIsInstance(square, Rectangle)
        self.assertIsInstance(square, Shape)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Square(0)


if __name__ == "__main__":
    unittest.main()
