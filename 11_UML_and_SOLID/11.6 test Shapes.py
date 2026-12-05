import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.6 Shapes.py"

spec = importlib.util.spec_from_file_location("shapes_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Rectangle = module.Rectangle
Square = module.Square
Shape = module.Shape
stretch = module.stretch


class TestShapes(unittest.TestCase):

    def test_rectangle_area(self):
        self.assertEqual(stretch(Rectangle(5, 4)), 20)

    def test_square_area(self):
        self.assertEqual(stretch(Square(5)), 25)

    def test_zero_area(self):
        self.assertEqual(stretch(Rectangle(0, 4)), 0)

    def test_shapes_are_immutable(self):
        rectangle = Rectangle(5, 4)

        with self.assertRaises(AttributeError):
            rectangle.width = 10

    def test_square_is_shape(self):
        self.assertIsInstance(Square(5), Shape)


if __name__ == "__main__":
    unittest.main()
