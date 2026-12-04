import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.8 Student.py"

специфікація = importlib.util.spec_from_file_location(
    "student", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Student = модуль.Student


class TestStudent(unittest.TestCase):

    def test_student_id(self):
        студент = Student(1, "Іван")

        self.assertEqual(студент.id, 1)

    def test_add_grade(self):
        студент = Student(2, "Олена")
        студент.add_grade(90)

        self.assertEqual(студент.grades, (90,))

    def test_change_name(self):
        студент = Student(3, "Петро")
        студент.name = "Андрій"

        self.assertEqual(студент.name, "Андрій")

    def test_invalid_grade(self):
        студент = Student(4, "Іван")

        with self.assertRaises(ValueError):
            студент.add_grade(150)

    def test_grades_cannot_be_changed(self):
        студент = Student(5, "Олена")
        студент.add_grade(80)

        оцінки = студент.grades

        self.assertIsInstance(оцінки, tuple)


if __name__ == "__main__":
    unittest.main()
