import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.6 Polynomial.py"
специфікація = importlib.util.spec_from_file_location("polynomial_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Polynomial = модуль.Polynomial


class TestPolynomial(unittest.TestCase):

    def test_addition(self):
        a = Polynomial([1, 2])
        b = Polynomial([3, 4])

        self.assertEqual((a + b)(2), 12)
        self.assertEqual(a(2), 5)

    def test_multiplication(self):
        a = Polynomial([1, 1])
        b = Polynomial([1, 1])

        self.assertEqual((a * b)(2), 9)

    def test_degree(self):
        a = Polynomial([1, 2, 3, 0])

        self.assertEqual(a.degree, 2)

    def test_invalid_data(self):
        with self.assertRaises(ValueError):
            Polynomial([])


if __name__ == "__main__":
    unittest.main()
