import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.6 Person.py"

специфікація = importlib.util.spec_from_file_location(
    "person_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Person = модуль.Person
Student = модуль.Student
Teacher = модуль.Teacher
get_students = модуль.get_students


class TestPerson(unittest.TestCase):
    def test_student_info(self):
        student = Student("Іваненко", 20, "КН-21")
        self.assertIn("група: КН-21", student.info())

    def test_teacher_info(self):
        teacher = Teacher("Петренко", 45, "Інформатики")
        self.assertIn("кафедра: Інформатики", teacher.info())

    def test_get_students(self):
        people = [
            Student("Іваненко", 20, "КН-21"),
            Teacher("Петренко", 45, "Інформатики"),
            Student("Коваленко", 19, "КН-22")
        ]

        self.assertEqual(len(get_students(people)), 2)

    def test_empty_list(self):
        self.assertEqual(get_students([]), [])

    def test_inheritance(self):
        student = Student("Іваненко", 20, "КН-21")
        self.assertIsInstance(student, Person)


if __name__ == "__main__":
    unittest.main()
