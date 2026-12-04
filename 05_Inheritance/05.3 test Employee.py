import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.3 Employee.py"

специфікація = importlib.util.spec_from_file_location(
    "employee_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Employee = модуль.Employee
Manager = модуль.Manager
Developer = модуль.Developer
total_payroll = модуль.total_payroll


class TestEmployee(unittest.TestCase):
    def test_employee_pay(self):
        employee = Employee("Іван", 15000)
        self.assertEqual(employee.pay(), 15000)

    def test_manager_bonus(self):
        manager = Manager("Олена", 20000, 5000)
        self.assertEqual(manager.pay(), 25000)

    def test_developer_bonus(self):
        developer = Developer("Петро", 25000, 8000)
        self.assertEqual(developer.pay(), 33000)

    def test_total_payroll(self):
        employees = [
            Employee("Іван", 15000),
            Manager("Олена", 20000, 5000),
            Developer("Петро", 25000, 8000)
        ]

        self.assertEqual(total_payroll(employees), 73000)

    def test_inheritance(self):
        manager = Manager("Олена", 20000, 5000)
        self.assertIsInstance(manager, Employee)

    def test_invalid_employee(self):
        with self.assertRaises(TypeError):
            total_payroll(["не працівник"])


if __name__ == "__main__":
    unittest.main()
