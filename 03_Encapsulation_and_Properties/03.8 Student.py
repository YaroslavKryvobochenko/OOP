class Student:
    """Клас для роботи зі студентом."""

    def __init__(self, student_id, name):
        """Створює студента."""
        self._id = student_id
        self.name = name
        self._grades = []

    @property
    def id(self):
        """Повертає ідентифікатор студента."""
        return self._id

    @property
    def name(self):
        """Повертає ім'я студента."""
        return self._name

    @name.setter
    def name(self, value):
        """Перевіряє та встановлює ім'я."""
        value = value.strip()

        if not value:
            raise ValueError("Ім'я не може бути порожнім")

        self._name = value

    @property
    def grades(self):
        """Повертає оцінки у вигляді кортежу."""
        return tuple(self._grades)

    def add_grade(self, grade):
        """Додає оцінку студента."""
        if not isinstance(grade, int) or not 0 <= grade <= 100:
            raise ValueError("Оцінка повинна бути від 0 до 100")

        self._grades.append(grade)


if __name__ == "__main__":
    студент1 = Student(1, "Іван")
    студент2 = Student(2, "Олена")

    студент1.add_grade(90)
    студент1.add_grade(85)

    студент2.add_grade(95)

    print(студент1.id, студент1.name, студент1.grades)
    print(студент2.id, студент2.name, студент2.grades)
