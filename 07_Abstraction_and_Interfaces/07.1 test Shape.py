import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.1 Shape.py"

специфікація = importlib.util.spec_from_file_location(
    "shape_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Shape = модуль.Shape
Rect = модуль.Rect
Circle = модуль.Circle


class TestShape(unittest.TestCase):

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Shape()

    def test_rectangle(self):
        rect = Rect(4, 5)

        self.assertEqual(rect.area(), 20)
        self.assertEqual(rect.perimeter(), 18)

    def test_circle(self):
        circle = Circle(2)

        self.assertAlmostEqual(circle.area(), 4 * 3.141592653589793)
        self.assertAlmostEqual(circle.perimeter(), 4 * 3.141592653589793)

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            Circle(0)


if __name__ == "__main__":
    unittest.main()
