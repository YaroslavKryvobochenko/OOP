class Employee:
    """Базовий клас працівника."""

    def __init__(self, name, rate):
        if rate < 0:
            raise ValueError("Ставка не може бути від'ємною")

        self.name = name
        self.rate = rate

    def pay(self):
        """Повертає основну зарплату."""
        return self.rate


class Manager(Employee):
    """Клас менеджера з додатковим бонусом."""

    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)

        if bonus < 0:
            raise ValueError("Бонус не може бути від'ємним")

        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Developer(Employee):
    """Клас розробника з надбавкою за рівень."""

    def __init__(self, name, rate, level_bonus):
        super().__init__(name, rate)

        if level_bonus < 0:
            raise ValueError("Надбавка не може бути від'ємною")

        self.level_bonus = level_bonus

    def pay(self):
        return super().pay() + self.level_bonus


def total_payroll(employees):
    """Підраховує загальну зарплату всіх працівників."""
    total = 0

    for employee in employees:
        if not isinstance(employee, Employee):
            raise TypeError("Список має містити працівників")

        total += employee.pay()

    return total


if __name__ == "__main__":
    employee = Employee("Іван", 15000)
    manager = Manager("Олена", 20000, 5000)
    developer = Developer("Петро", 25000, 8000)

    employees = [employee, manager, developer]

    for person in employees:
        print(person.name, person.pay())

    print("Загальна зарплата:", total_payroll(employees))
