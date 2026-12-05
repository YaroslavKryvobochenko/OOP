class Employee:
    """Працівник. Агрегація: може входити до кількох Team."""

    def __init__(self, name, salary):
        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")

        self.name = name
        self.salary = salary
        self.__teams = set()

    @property
    def teams(self):
        """Повертає команди працівника без можливості змінити набір."""
        return tuple(self.__teams)


class Team:
    """Команда. Агрегація: містить незалежні об'єкти Employee."""

    def __init__(self, name):
        self.name = name
        self.__members = set()

    def add_member(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("Очікується об'єкт Employee")

        self.__members.add(employee)
        employee._Employee__teams.add(self)

    def remove_member(self, employee):
        if employee not in self.__members:
            return

        self.__members.remove(employee)
        employee._Employee__teams.discard(self)

    def members(self):
        return tuple(self.__members)

    def total_salary(self):
        return sum(employee.salary for employee in self.__members)


if __name__ == "__main__":
    anna = Employee("Анна", 30000)
    ivan = Employee("Іван", 25000)

    developers = Team("Розробники")
    testers = Team("Тестувальники")

    developers.add_member(anna)
    developers.add_member(ivan)
    testers.add_member(anna)

    print("Розробники:", [e.name for e in developers.members()])
    print("Команди Анни:", [t.name for t in anna.teams])
    print("Зарплати розробників:", developers.total_salary())
