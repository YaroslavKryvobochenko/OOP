import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.4 MathUtils.py"
специфікація = importlib.util.spec_from_file_location("math_utils", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

MathUtils = модуль.MathUtils


class TestMathUtils(unittest.TestCase):

    def test_gcd(self):
        self.assertEqual(MathUtils.gcd(12, 8), 4)

    def test_is_prime(self):
        self.assertTrue(MathUtils.is_prime(7))
        self.assertFalse(MathUtils.is_prime(8))

    def test_factorial(self):
        self.assertEqual(MathUtils.factorial(5), 120)
        self.assertEqual(MathUtils.factorial(0), 1)

    def test_fibonacci(self):
        self.assertEqual(MathUtils.fibonacci(7), 13)

    def test_negative_factorial(self):
        with self.assertRaises(ValueError):
            MathUtils.factorial(-1)


if __name__ == "__main__":
    unittest.main()
