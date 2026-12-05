from dataclasses import dataclass, field, asdict, replace


@dataclass(order=True)
class Point:
    """Точка з координатами x та y."""
    x: int
    y: int


@dataclass
class Student:
    """Студент із групою та списком оцінок."""
    name: str
    group: str = "КН-21"
    grades: list = field(default_factory=list)


if __name__ == "__main__":
    points = [
        Point(3, 4),
        Point(1, 2),
        Point(2, 1)
    ]

    print("Сортування:", sorted(points))

    student = Student("Олена", grades=[10, 11, 12])

    print("Студент:", student)
    print("Словник:", asdict(student))

    new_student = replace(student, name="Іван")

    print("Копія:", new_student)
