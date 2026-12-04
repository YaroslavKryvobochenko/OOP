
import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.1 Employee.py"
специфікація = importlib.util.spec_from_file_location("employee", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Employee = модуль.Employee


class TestEmployee(unittest.TestCase):

    def test_default_salary(self):
        працівник = Employee("Іван")
        self.assertEqual(працівник.salary, 10000)

    def test_raise_salary(self):
        працівник = Employee("Олена", 10000)
        працівник.raise_salary(10)
        self.assertEqual(працівник.salary, 11000)

    def test_negative_percent(self):
        працівник = Employee("Петро")
        with self.assertRaises(ValueError):
            працівник.raise_salary(-5)


if __name__ == "__main__":
    unittest.main()
