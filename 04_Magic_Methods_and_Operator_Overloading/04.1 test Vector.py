import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.1 Vector.py"
специфікація = importlib.util.spec_from_file_location("vector_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Vector = модуль.Vector


class TestVector(unittest.TestCase):

    def test_add(self):
        a = Vector(2, 3)
        b = Vector(1, 4)

        self.assertEqual(a + b, Vector(3, 7))
        self.assertEqual(a, Vector(2, 3))

    def test_multiply(self):
        a = Vector(2, 3)

        self.assertEqual(a * 2, Vector(4, 6))
        self.assertEqual(2 * a, Vector(4, 6))

    def test_length_and_dot(self):
        a = Vector(3, 4)
        b = Vector(2, 1)

        self.assertEqual(abs(a), 5)
        self.assertEqual(a.dot(b), 10)

    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            Vector("x", 2)


if __name__ == "__main__":
    unittest.main()
