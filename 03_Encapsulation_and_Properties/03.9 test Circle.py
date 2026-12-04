import unittest
import importlib.util
from pathlib import Path
import math

шлях = Path(__file__).parent / "03.9 Circle.py"

специфікація = importlib.util.spec_from_file_location(
    "circle", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Circle = модуль.Circle


class TestCircle(unittest.TestCase):

    def test_area(self):
        коло = Circle(5)

        self.assertAlmostEqual(коло.area, math.pi * 25)

    def test_cache(self):
        коло = Circle(5)

        коло.area
        коло.area

        self.assertEqual(коло.compute_count, 1)

    def test_recalculate_after_radius_change(self):
        коло = Circle(5)

        коло.area
        коло.radius = 10
        коло.area

        self.assertEqual(коло.compute_count, 2)

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            Circle(-5)

    def test_change_radius(self):
        коло = Circle(5)
        коло.radius = 8

        self.assertEqual(коло.radius, 8)


if __name__ == "__main__":
    unittest.main()
