from dataclasses import dataclass
from collections import defaultdict


@dataclass
class Employee:
    """Працівник із відділом та зарплатою."""
    name: str
    dept: str
    salary: float


def sort_employees(items):
    """Сортує працівників за відділом і зарплатою за спаданням."""
    return sorted(
        items,
        key=lambda employee: (
            employee.dept,
            -employee.salary
        )
    )


def group_by(items, key):
    """Групує елементи за результатом функції key."""
    groups = defaultdict(list)

    for item in items:
        groups[key(item)].append(item)

    return dict(groups)


def top_n(items, n):
    """Повертає n працівників із найбільшою зарплатою."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    return sorted(
        items,
        key=lambda employee: employee.salary,
        reverse=True
    )[:n]


def dept_totals(items):
    """Обчислює загальну зарплату кожного відділу."""
    totals = {}

    for employee in items:
        if employee.dept not in totals:
            totals[employee.dept] = 0

        totals[employee.dept] += employee.salary

    return totals


if __name__ == "__main__":
    employees = [
        Employee("Олена", "IT", 50000),
        Employee("Іван", "HR", 30000),
        Employee("Петро", "IT", 60000),
        Employee("Марія", "HR", 35000)
    ]

    print("Сортування:", sort_employees(employees))
    print("Групування:", group_by(employees, lambda e: e.dept))
    print("Топ:", top_n(employees, 2))
    print("Зарплати відділів:", dept_totals(employees))
