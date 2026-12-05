import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.9 Employee.py"

специфікація = importlib.util.spec_from_file_location(
    "employee_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Employee = модуль.Employee
sort_employees = модуль.sort_employees
group_by = модуль.group_by
top_n = модуль.top_n
dept_totals = модуль.dept_totals


class TestEmployee(unittest.TestCase):

    def setUp(self):
        self.employees = [
            Employee("Олена", "IT", 50000),
            Employee("Іван", "HR", 30000),
            Employee("Петро", "IT", 60000),
            Employee("Марія", "HR", 35000)
        ]

    def test_sort_employees(self):
        result = sort_employees(self.employees)

        self.assertEqual(
            [employee.name for employee in result],
            ["Петро", "Олена", "Марія", "Іван"]
        )

    def test_group_by(self):
        result = group_by(
            self.employees,
            lambda employee: employee.dept
        )

        self.assertEqual(len(result["IT"]), 2)
        self.assertEqual(len(result["HR"]), 2)

    def test_top_n(self):
        result = top_n(self.employees, 2)

        self.assertEqual(
            [employee.salary for employee in result],
            [60000, 50000]
        )

    def test_top_n_empty(self):
        self.assertEqual(top_n([], 3), [])

    def test_invalid_n(self):
        with self.assertRaises(ValueError):
            top_n(self.employees, -1)

    def test_dept_totals(self):
        result = dept_totals(self.employees)

        self.assertEqual(result["IT"], 110000)
        self.assertEqual(result["HR"], 65000)


if __name__ == "__main__":
    unittest.main()
