import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.5 Complex.py"
специфікація = importlib.util.spec_from_file_location("complex_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Complex = модуль.Complex


class TestComplex(unittest.TestCase):

    def test_addition(self):
        a = Complex(2, 3)
        b = Complex(1, 4)

        self.assertEqual(a + b, Complex(3, 7))
        self.assertEqual(a, Complex(2, 3))

    def test_multiplication(self):
        a = Complex(2, 3)
        b = Complex(1, 4)

        self.assertEqual(a * b, Complex(-10, 11))

    def test_real_numbers(self):
        a = Complex(2, 3)

        self.assertEqual(a + 2, Complex(4, 3))
        self.assertEqual(2 + a, Complex(4, 3))
        self.assertEqual(2 * a, Complex(4, 6))

    def test_abs_and_conjugate(self):
        a = Complex(3, 4)

        self.assertEqual(abs(a), 5)
        self.assertEqual(a.conjugate(), Complex(3, -4))

    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            Complex("abc", 2)


if __name__ == "__main__":
    unittest.main()
