class Person:
    """Базовий клас людини."""

    def __init__(self, surname, age):
        if not surname:
            raise ValueError("Прізвище не може бути порожнім")

        if age < 0:
            raise ValueError("Вік не може бути від'ємним")

        self.surname = surname
        self.age = age

    def info(self):
        """Повертає основну інформацію про людину."""
        return f"Прізвище: {self.surname}, вік: {self.age}"


class Student(Person):
    """Клас студента."""

    def __init__(self, surname, age, group):
        super().__init__(surname, age)
        self.group = group

    def info(self):
        return f"{super().info()}, група: {self.group}"


class Teacher(Person):
    """Клас викладача."""

    def __init__(self, surname, age, department):
        super().__init__(surname, age)
        self.department = department

    def info(self):
        return f"{super().info()}, кафедра: {self.department}"


def get_students(people):
    """Повертає список студентів."""
    students = []

    for person in people:
        if isinstance(person, Student):
            students.append(person)

    return students


if __name__ == "__main__":
    people = [
        Student("Іваненко", 20, "КН-21"),
        Teacher("Петренко", 45, "Інформатики"),
        Student("Коваленко", 19, "КН-22")
    ]

    for person in people:
        print(person.info())

    print("Кількість студентів:", len(get_students(people)))
