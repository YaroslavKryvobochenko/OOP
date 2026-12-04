import importlib.util
from pathlib import Path


# Завантажуємо клас Book із завдання 1.4
шлях = Path(__file__).parent / "1.4 Book.py"

специфікація = importlib.util.spec_from_file_location(
    "book_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Book = модуль.Book


class Library:
    """Клас для роботи з бібліотекою."""

    def __init__(self):
        self.books = []

    def add(self, book):
        """Додає книгу до бібліотеки."""
        self.books.append(book)

    def find(self, author):
        """Знаходить книги за автором."""
        result = []

        for book in self.books:
            if book.author == author:
                result.append(book)

        return result

    def total_pages(self):
        """Повертає загальну кількість сторінок."""
        total = 0

        for book in self.books:
            total += book.pages

        return total

    def longest(self):
        """Повертає книгу з найбільшою кількістю сторінок."""
        if len(self.books) == 0:
            return None

        longest_book = self.books[0]

        for book in self.books:
            if book.pages > longest_book.pages:
                longest_book = book

        return longest_book


if __name__ == "__main__":
    бібліотека = Library()

    книга1 = Book("Кобзар", "Тарас Шевченко", 200)
    книга2 = Book("Лісова пісня", "Леся Українка", 100)
    книга3 = Book("Гайдамаки", "Тарас Шевченко", 300)

    бібліотека.add(книга1)
    бібліотека.add(книга2)
    бібліотека.add(книга3)

    print("Книги Шевченка:", len(бібліотека.find("Тарас Шевченко")))
    print("Усього сторінок:", бібліотека.total_pages())
    print("Найдовша книга:", бібліотека.longest().title)
