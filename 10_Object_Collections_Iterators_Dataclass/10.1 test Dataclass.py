import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.1 Dataclass.py"

специфікація = importlib.util.spec_from_file_location(
    "dataclass_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Point = модуль.Point
Student = модуль.Student
asdict = модуль.asdict
replace = модуль.replace


class TestDataclass(unittest.TestCase):

    def test_point_equality(self):
        self.assertEqual(Point(1, 2), Point(1, 2))

    def test_point_sorting(self):
        points = [Point(3, 1), Point(1, 2), Point(2, 1)]

        self.assertEqual(
            sorted(points),
            [Point(1, 2), Point(2, 1), Point(3, 1)]
        )

    def test_student_default_values(self):
        student = Student("Олена")

        self.assertEqual(student.group, "КН-21")
        self.assertEqual(student.grades, [])

    def test_student_lists_are_independent(self):
        first = Student("Олена")
        second = Student("Іван")

        first.grades.append(12)

        self.assertEqual(second.grades, [])

    def test_asdict_and_replace(self):
        student = Student("Олена", grades=[10, 11])
        data = asdict(student)
        new_student = replace(student, name="Іван")

        self.assertEqual(data["name"], "Олена")
        self.assertEqual(new_student.name, "Іван")
        self.assertEqual(new_student.grades, [10, 11])


if __name__ == "__main__":
    unittest.main()
