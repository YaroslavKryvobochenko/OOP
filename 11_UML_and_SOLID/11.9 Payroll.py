from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Employee:
    """Дані працівника."""

    name: str
    position: str
    base_salary: float


class SalaryStrategy(ABC):
    """Інтерфейс розрахунку зарплати."""

    @abstractmethod
    def calculate(self, employee):
        pass


class ManagerSalary(SalaryStrategy):
    """Розрахунок зарплати менеджера."""

    def calculate(self, employee):
        return employee.base_salary + 5000


class DeveloperSalary(SalaryStrategy):
    """Розрахунок зарплати розробника."""

    def calculate(self, employee):
        return employee.base_salary + 10000


class RegularSalary(SalaryStrategy):
    """Звичайна зарплата."""

    def calculate(self, employee):
        return employee.base_salary


class EmployeeRepository:
    """Зберігає працівників."""

    def __init__(self):
        self.employees = []

    def save(self, employee):
        self.employees.append(employee)


class PayslipFormatter:
    """Створює розрахунковий лист."""

    def format(self, employee, salary):
        return (
            f"Працівник: {employee.name}\n"
            f"Посада: {employee.position}\n"
            f"Зарплата: {salary}"
        )


class Payroll:
    """Організовує розрахунок і збереження зарплати."""

    def __init__(self, repository, formatter):
        self.repository = repository
        self.formatter = formatter

    def process(self, employee, strategy):
        """Розраховує зарплату, зберігає працівника та формує лист."""
        salary = strategy.calculate(employee)
        self.repository.save(employee)

        payslip = self.formatter.format(employee, salary)

        return salary, payslip


# Нову стратегію можна додати без зміни Payroll.
class DirectorSalary(SalaryStrategy):
    """Розрахунок зарплати директора."""

    def calculate(self, employee):
        return employee.base_salary + 20000


if __name__ == "__main__":
    employee = Employee("Іван", "Developer", 30000)

    repository = EmployeeRepository()
    formatter = PayslipFormatter()

    payroll = Payroll(repository, formatter)

    salary, payslip = payroll.process(
        employee,
        DeveloperSalary()
    )

    print(payslip)
