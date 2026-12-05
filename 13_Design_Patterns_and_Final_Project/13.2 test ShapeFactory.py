
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.2 ShapeFactory.py"

spec = importlib.util.spec_from_file_location("shapes", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestShapeFactory(unittest.TestCase):
    """Перевіряє створення фігур."""

    def test_circle(self):
        shape = module.ShapeFactory.create("circle", 2)
        self.assertAlmostEqual(shape.area(), 12.56)

    def test_rectangle(self):
        shape = module.ShapeFactory.create("rectangle", 3, 4)
        self.assertEqual(shape.area(), 12)

    def test_square(self):
        shape = module.ShapeFactory.create("square", 5)
        self.assertEqual(shape.area(), 25)

    def test_triangle(self):
        shape = module.ShapeFactory.create("triangle", 6, 4)
        self.assertEqual(shape.area(), 12)

    def test_unknown_shape(self):
        with self.assertRaises(ValueError):
            module.ShapeFactory.create("unknown")

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            module.ShapeFactory.create("circle", 0)


if __name__ == "__main__":
    unittest.main()
