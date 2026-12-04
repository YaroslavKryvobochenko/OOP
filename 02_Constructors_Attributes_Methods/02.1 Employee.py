class Employee:
    """Клас для роботи з працівниками."""

    count = 0

    def __init__(self, name, salary=10000):
        """Створює працівника."""
        self.name = name
        self.salary = salary

        Employee.count += 1

    def raise_salary(self, percent):
        """Збільшує зарплату на відсоток."""
        if percent < 0:
            raise ValueError("Відсоток не може бути від'ємним")

        self.salary += self.salary * percent / 100


if __name__ == "__main__":
    працівник1 = Employee("Іван")
    працівник2 = Employee("Олена", 15000)

    працівник1.raise_salary(10)

    print(працівник1.name, працівник1.salary)
    print(працівник2.name, працівник2.salary)
    print("Кількість працівників:", Employee.count)
