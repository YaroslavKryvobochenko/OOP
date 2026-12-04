class Library:
    """Клас для роботи з бібліотекою."""

    def __init__(self):
        self.books = []

    def add(self, book):
        """Додає книгу до бібліотеки."""
        self.books.append(book)

    def find(self, author):
        """Знаходить книги за автором."""
        return [
            book for book in self.books
            if book.author == author
        ]

    def total_pages(self):
        """Обчислює загальну кількість сторінок."""
        return sum(book.pages for book in self.books)

    def longest(self):
        """Повертає найдовшу книгу."""
        if not self.books:
            return None

        return max(self.books, key=lambda book: book.pages)


if __name__ == "__main__":
    from pathlib import Path
    import importlib.util

    шлях = Path(__file__).parent / "1.4 Book.py"

    специфікація = importlib.util.spec_from_file_location(
        "book_module", шлях
    )

    модуль = importlib.util.module_from_spec(специфікація)
    специфікація.loader.exec_module(модуль)

    Book = модуль.Book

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
