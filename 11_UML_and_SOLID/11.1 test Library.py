import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.1 Library.py"

spec = importlib.util.spec_from_file_location(
    "library_module", path
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Library = module.Library
Book = module.Book
Member = module.Member


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.book = Book("Кобзар", "Тарас Шевченко")
        self.member = Member("Іван")

        self.library.add_book(self.book)
        self.library.register(self.member)

    def test_lend_book(self):
        loan = self.library.lend(self.member, "Кобзар")

        self.assertEqual(loan.book.title, "Кобзар")
        self.assertFalse(self.book.available)

    def test_return_book(self):
        loan = self.library.lend(self.member, "Кобзар")
        self.library.return_book(loan)

        self.assertTrue(self.book.available)

    def test_book_not_found(self):
        with self.assertRaises(ValueError):
            self.library.lend(self.member, "Невідома книга")

    def test_book_already_lent(self):
        self.library.lend(self.member, "Кобзар")

        with self.assertRaises(ValueError):
            self.library.lend(self.member, "Кобзар")

    def test_member_not_registered(self):
        other_member = Member("Петро")

        with self.assertRaises(ValueError):
            self.library.lend(other_member, "Кобзар")

    def test_loan_history(self):
        loan = self.library.lend(self.member, "Кобзар")

        self.assertEqual(len(self.library.loans), 1)
        self.assertIs(self.library.loans[0], loan)

    def test_return_loan_twice(self):
        loan = self.library.lend(self.member, "Кобзар")
        self.library.return_book(loan)

        with self.assertRaises(ValueError):
            self.library.return_book(loan)


if __name__ == "__main__":
    unittest.main()
