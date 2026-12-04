"""Тести до задачі 1.10."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Library
шлях = Path(__file__).parent / "1.10 Library.py"

специфікація = importlib.util.spec_from_file_location(
    "library_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Library = модуль.Library


# Завантажуємо клас Book
шлях = Path(__file__).parent / "1.4 Book.py"

специфікація = importlib.util.spec_from_file_location(
    "book_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Book = модуль.Book


class TestLibrary(unittest.TestCase):
    """Тести класу Library."""

    def test_add_book(self):
        """Перевірка додавання книги."""
        бібліотека = Library()
        книга = Book("Кобзар", "Тарас Шевченко", 200)

        бібліотека.add(книга)

        self.assertEqual(len(бібліотека.books), 1)

    def test_find_by_author(self):
        """Перевірка пошуку за автором."""
        бібліотека = Library()

        книга1 = Book("Кобзар", "Тарас Шевченко", 200)
        книга2 = Book("Лісова пісня", "Леся Українка", 100)

        бібліотека.add(книга1)
        бібліотека.add(книга2)

        self.assertEqual(
            бібліотека.find("Тарас Шевченко"),
            [книга1]
        )

    def test_total_pages(self):
        """Перевірка загальної кількості сторінок."""
        бібліотека = Library()

        бібліотека.add(Book("Кобзар", "Тарас Шевченко", 200))
        бібліотека.add(Book("Лісова пісня", "Леся Українка", 100))

        self.assertEqual(бібліотека.total_pages(), 300)

    def test_longest(self):
        """Перевірка пошуку найдовшої книги."""
        бібліотека = Library()

        коротка = Book("Книга 1", "Автор 1", 100)
        довга = Book("Книга 2", "Автор 2", 300)

        бібліотека.add(коротка)
        бібліотека.add(довга)

        self.assertEqual(бібліотека.longest(), довга)

    def test_empty_library(self):
        """Перевірка порожньої бібліотеки."""
        бібліотека = Library()

        self.assertEqual(бібліотека.find("Автор"), [])
        self.assertEqual(бібліотека.total_pages(), 0)
        self.assertIsNone(бібліотека.longest())


if __name__ == "__main__":
    unittest.main()
