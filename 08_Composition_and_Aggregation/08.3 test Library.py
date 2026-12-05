import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.3 Library.py"

специфікація = importlib.util.spec_from_file_location(
    "library_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Book = модуль.Book
Library = модуль.Library
Reader = модуль.Reader


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.reader = Reader("Олена")
        self.book = Book("Кобзар")

        self.library.add_book(self.book)

    def test_add_book(self):
        self.assertEqual(self.library.titles(), ("Кобзар",))

    def test_borrow_book(self):
        self.reader.borrow(self.library, "Кобзар")

        self.assertEqual(self.library.titles(), ())
        self.assertEqual(
            self.reader.borrowed_books()[0].title,
            "Кобзар"
        )

    def test_give_back_book(self):
        self.reader.borrow(self.library, "Кобзар")
        self.reader.give_back(self.library, "Кобзар")

        self.assertEqual(self.library.titles(), ("Кобзар",))
        self.assertEqual(self.reader.borrowed_books(), ())

    def test_book_lives_after_library_deletion(self):
        self.reader.borrow(self.library, "Кобзар")
        del self.library

        self.assertEqual(
            self.reader.borrowed_books()[0].title,
            "Кобзар"
        )

    def test_duplicate_book(self):
        with self.assertRaises(ValueError):
            self.library.add_book(Book("Кобзар"))

    def test_missing_book(self):
        with self.assertRaises(KeyError):
            self.reader.borrow(self.library, "Невідома книга")


if __name__ == "__main__":
    unittest.main()
