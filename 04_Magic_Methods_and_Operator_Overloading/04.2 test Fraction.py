import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.2 Fraction.py"
специфікація = importlib.util.spec_from_file_location("fraction_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Fraction = модуль.Fraction


class TestFraction(unittest.TestCase):

    def test_reduction(self):
        a = Fraction(2, 4)

        self.assertEqual(a, Fraction(1, 2))
        self.assertEqual(str(a), "1/2")

    def test_add_and_multiply(self):
        a = Fraction(1, 2)
        b = Fraction(1, 3)

        self.assertEqual(a + b, Fraction(5, 6))
        self.assertEqual(a * b, Fraction(1, 6))
        self.assertEqual(a, Fraction(1, 2))

    def test_comparison(self):
        a = Fraction(1, 2)
        b = Fraction(2, 3)

        self.assertTrue(a < b)
        self.assertTrue(b > a)
        self.assertNotEqual(a, b)

    def test_float_and_invalid(self):
        self.assertEqual(float(Fraction(1, 2)), 0.5)

        with self.assertRaises(ValueError):
            Fraction(1, 0)


if __name__ == "__main__":
    unittest.main()
