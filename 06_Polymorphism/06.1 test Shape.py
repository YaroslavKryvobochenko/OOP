import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.1 Shape.py"

специфікація = importlib.util.spec_from_file_location(
    "shape_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Circle = модуль.Circle
Rectangle = модуль.Rectangle
Triangle = модуль.Triangle
total_area = модуль.total_area
largest = модуль.largest
sort_by_area = модуль.sort_by_area


class TestShape(unittest.TestCase):
    def test_circle_area(self):
        circle = Circle(2)
        self.assertAlmostEqual(circle.area(), 4 * 3.141592653589793)

    def test_rectangle_perimeter(self):
        rectangle = Rectangle(4, 5)
        self.assertEqual(rectangle.perimeter(), 18)

    def test_triangle_area(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.area(), 6)

    def test_total_area(self):
        shapes = [Rectangle(2, 3), Rectangle(4, 5)]
        self.assertEqual(total_area(shapes), 26)

    def test_largest(self):
        shapes = [Circle(1), Rectangle(4, 5)]
        self.assertIs(largest(shapes), shapes[1])

    def test_empty_list(self):
        self.assertIsNone(largest([]))
        self.assertEqual(total_area([]), 0)

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1, 2, 5)


if __name__ == "__main__":
    unittest.main()
