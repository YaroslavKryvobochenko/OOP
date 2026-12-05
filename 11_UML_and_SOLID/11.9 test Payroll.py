import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.9 Payroll.py"

spec = importlib.util.spec_from_file_location(
    "payroll_module", path
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Employee = module.Employee
ManagerSalary = module.ManagerSalary
DeveloperSalary = module.DeveloperSalary
RegularSalary = module.RegularSalary
DirectorSalary = module.DirectorSalary
EmployeeRepository = module.EmployeeRepository
PayslipFormatter = module.PayslipFormatter
Payroll = module.Payroll


class TestPayroll(unittest.TestCase):

    def setUp(self):
        self.employee = Employee("Іван", "Developer", 30000)

        self.repository = EmployeeRepository()
        self.formatter = PayslipFormatter()

        self.payroll = Payroll(
            self.repository,
            self.formatter
        )

    def test_regular_salary(self):
        salary = RegularSalary().calculate(self.employee)
        self.assertEqual(salary, 30000)

    def test_manager_salary(self):
        salary = ManagerSalary().calculate(self.employee)
        self.assertEqual(salary, 35000)

    def test_developer_salary(self):
        salary = DeveloperSalary().calculate(self.employee)
        self.assertEqual(salary, 40000)

    def test_employee_is_saved(self):
        self.payroll.process(
            self.employee,
            DeveloperSalary()
        )

        self.assertEqual(
            self.repository.employees,
            [self.employee]
        )

    def test_payslip_contains_name(self):
        salary, payslip = self.payroll.process(
            self.employee,
            DeveloperSalary()
        )

        self.assertIn("Іван", payslip)
        self.assertIn("40000", payslip)

    def test_new_salary_strategy(self):
        salary = DirectorSalary().calculate(self.employee)

        self.assertEqual(salary, 50000)


if __name__ == "__main__":
    unittest.main()

