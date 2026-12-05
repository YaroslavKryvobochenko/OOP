
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.2 ShapeFactory.py"

spec = importlib.util.spec_from_file_location("shapes", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

ShapeFactory = module.ShapeFactory


class TestShapeFactory(unittest.TestCase):
    """Тести фабрики фігур."""

    def test_circle(self):
        circle = ShapeFactory.create("circle", 2)
        self.assertAlmostEqual(circle.area(), 12.56)

    def test_square(self):
        square = ShapeFactory.create("square", 4)
        self.assertEqual(square.area(), 16)

    def test_new_shape(self):
        triangle = ShapeFactory.create("triangle", 6, 4)
        self.assertEqual(triangle.area(), 12)

    def test_unknown_shape(self):
        with self.assertRaises(ValueError):
            ShapeFactory.create("unknown")


if __name__ == "__main__":
    unittest.main()
