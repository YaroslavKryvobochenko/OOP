class Student:
    """Клас для роботи з оцінками студента."""

    def __init__(self, surname):
        self.surname = surname
        self.grades = []

    def add_grade(self, grade):
        """Додає оцінку."""
        if grade < 0 or grade > 100:
            raise ValueError("Оцінка повинна бути від 0 до 100")

        self.grades.append(grade)

    def average(self):
        """Обчислює середню оцінку."""
        if not self.grades:
            return 0

        return sum(self.grades) / len(self.grades)

    def best(self):
        """Повертає найкращу оцінку."""
        if not self.grades:
            return None

        return max(self.grades)

    def has_debt(self):
        """Перевіряє наявність оцінок нижче 60."""
        return any(grade < 60 for grade in self.grades)


if __name__ == "__main__":
    студент = Student("Коваль")

    студент.add_grade(80)
    студент.add_grade(100)

    print("Середня оцінка:", студент.average())
    print("Найкраща оцінка:", студент.best())
    print("Є борг:", студент.has_debt())
