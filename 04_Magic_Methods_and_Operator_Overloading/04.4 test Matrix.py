import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.4 Matrix.py"
специфікація = importlib.util.spec_from_file_location("matrix_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Matrix = модуль.Matrix


class TestMatrix(unittest.TestCase):

    def test_addition(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])

        self.assertEqual(a + b, Matrix([[6, 8], [10, 12]]))
        self.assertEqual(a, Matrix([[1, 2], [3, 4]]))

    def test_multiply_by_number(self):
        a = Matrix([[1, 2], [3, 4]])

        self.assertEqual(a * 2, Matrix([[2, 4], [6, 8]]))
        self.assertEqual(2 * a, Matrix([[2, 4], [6, 8]]))

    def test_matrix_multiplication(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[2, 0], [1, 2]])

        self.assertEqual(a * b, Matrix([[4, 4], [10, 8]]))

    def test_access_and_invalid_data(self):
        a = Matrix([[1, 2], [3, 4]])

        self.assertEqual(a[0][1], 2)
        self.assertEqual(a[0, 1], 2)

        with self.assertRaises(ValueError):
            Matrix([[1, 2], [3]])


if __name__ == "__main__":
    unittest.main()
