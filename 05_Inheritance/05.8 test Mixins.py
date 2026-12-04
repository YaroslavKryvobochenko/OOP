import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.8 Mixins.py"

специфікація = importlib.util.spec_from_file_location(
    "mixins_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Point = модуль.Point
Book = модуль.Book
ReprMixin = модуль.ReprMixin
EqMixin = модуль.EqMixin


class TestMixins(unittest.TestCase):
    def test_point_repr(self):
        point = Point(2, 5)
        self.assertEqual(repr(point), "Point(x=2, y=5)")

    def test_point_equal(self):
        point1 = Point(2, 5)
        point2 = Point(2, 5)
        self.assertEqual(point1, point2)

    def test_point_not_equal(self):
        point1 = Point(2, 5)
        point2 = Point(3, 5)
        self.assertNotEqual(point1, point2)

    def test_book_repr(self):
        book = Book("Кобзар", "Тарас Шевченко")
        self.assertIn("Кобзар", repr(book))

    def test_mixins_inheritance(self):
        point = Point(1, 2)
        self.assertIsInstance(point, ReprMixin)
        self.assertIsInstance(point, EqMixin)


if __name__ == "__main__":
    unittest.main()
