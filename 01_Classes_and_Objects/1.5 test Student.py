"""Тести до задачі 1.5."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Student
шлях = Path(__file__).parent / "1.5 Student.py"

специфікація = importlib.util.spec_from_file_location(
    "student_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Student = модуль.Student


class TestStudent(unittest.TestCase):
    """Тести класу Student."""

    def test_average_and_best(self):
        """Перевірка середньої та найкращої оцінки."""
        студент = Student("Коваль")
        студент.add_grade(80)
        студент.add_grade(100)

        self.assertEqual(студент.average(), 90)
        self.assertEqual(студент.best(), 100)

    def test_empty_grades(self):
        """Перевірка студента без оцінок."""
        студент = Student("Коваль")

        self.assertEqual(студент.average(), 0)
        self.assertIsNone(студент.best())

    def test_has_debt(self):
        """Перевірка наявності боргу."""
        студент = Student("Коваль")
        студент.add_grade(50)

        self.assertTrue(студент.has_debt())

    def test_no_debt(self):
        """Перевірка відсутності боргу."""
        студент = Student("Коваль")
        студент.add_grade(60)

        self.assertFalse(студент.has_debt())

    def test_invalid_grade(self):
        """Перевірка некоректної оцінки."""
        студент = Student("Коваль")

        with self.assertRaises(ValueError):
            студент.add_grade(101)


if __name__ == "__main__":
    unittest.main()
