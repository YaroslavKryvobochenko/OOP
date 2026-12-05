import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.6 Repository.py"

специфікація = importlib.util.spec_from_file_location(
    "repository_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Repository = модуль.Repository
Student = модуль.Student
InMemoryRepository = модуль.InMemoryRepository


class TestRepository(unittest.TestCase):

    def setUp(self):
        self.repository = InMemoryRepository()

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Repository()

    def test_add_and_get(self):
        student = Student(1, "Олена")
        self.repository.add(student)

        self.assertEqual(self.repository.get(1).name, "Олена")

    def test_duplicate_id(self):
        self.repository.add(Student(1, "Олена"))

        with self.assertRaises(ValueError):
            self.repository.add(Student(1, "Іван"))

    def test_all(self):
        self.repository.add(Student(1, "Олена"))
        self.repository.add(Student(2, "Іван"))

        self.assertEqual(len(self.repository.all()), 2)

    def test_remove(self):
        self.repository.add(Student(1, "Олена"))
        self.repository.remove(1)

        self.assertEqual(self.repository.all(), [])

    def test_missing_student(self):
        with self.assertRaises(KeyError):
            self.repository.get(100)


if __name__ == "__main__":
    unittest.main()
