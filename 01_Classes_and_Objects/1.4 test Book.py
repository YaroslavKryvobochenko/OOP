"""Тести до задачі 1.4."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Book
шлях = Path(__file__).parent / "1.4 Book.py"

специфікація = importlib.util.spec_from_file_location(
    "book_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Book = модуль.Book


class TestBook(unittest.TestCase):
    """Тести класу Book."""

    def test_create_book(self):
        """Перевірка створення книги."""
        книга = Book("Кобзар", "Тарас Шевченко", 200)

        self.assertEqual(книга.title, "Кобзар")
        self.assertEqual(книга.current_page, 0)

    def test_read(self):
        """Перевірка читання сторінок."""
        книга = Book("Кобзар", "Тарас Шевченко", 200)
        книга.read(50)

        self.assertEqual(книга.current_page, 50)

    def test_progress(self):
        """Перевірка прогресу читання."""
        книга = Book("Кобзар", "Тарас Шевченко", 200)
        книга.read(100)

        self.assertEqual(книга.progress(), 50)

    def test_not_read_beyond_end(self):
        """Перевірка обмеження кількості сторінок."""
        книга = Book("Кобзар", "Тарас Шевченко", 200)
        книга.read(250)

        self.assertEqual(книга.current_page, 200)

    def test_is_finished(self):
        """Перевірка завершення читання."""
        книга = Book("Кобзар", "Тарас Шевченко", 200)
        книга.read(200)

        self.assertTrue(книга.is_finished())


if __name__ == "__main__":
    unittest.main()
