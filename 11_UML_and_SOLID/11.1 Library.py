class Book:
    """Книга бібліотеки."""

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Member:
    """Читач бібліотеки."""

    def __init__(self, name):
        self.name = name


class Loan:
    """Позика книги читачем."""

    def __init__(self, member, book):
        self.member = member
        self.book = book


class Library:
    """Бібліотека з книгами, читачами та журналом позик."""

    def __init__(self):
        self._books = []
        self._members = []
        self._loans = []
        self._active_loans = []

    def add_book(self, book):
        """Додає книгу до бібліотеки."""
        if not isinstance(book, Book):
            raise TypeError("Потрібно передати книгу")

        self._books.append(book)

    def register(self, member):
        """Реєструє читача."""
        if not isinstance(member, Member):
            raise TypeError("Потрібно передати читача")

        if member not in self._members:
            self._members.append(member)

    def lend(self, member, title):
        """Видає книгу читачеві."""
        if member not in self._members:
            raise ValueError("Читач не зареєстрований")

        book = None

        for item in self._books:
            if item.title == title:
                book = item
                break

        if book is None:
            raise ValueError("Такої книги немає в бібліотеці")

        if not book.available:
            raise ValueError("Книга вже видана")

        book.available = False

        loan = Loan(member, book)
        self._loans.append(loan)
        self._active_loans.append(loan)

        return loan

    def return_book(self, loan):
        """Повертає книгу до бібліотеки."""
        if loan not in self._active_loans:
            raise ValueError("Ця позика не є активною")

        loan.book.available = True
        self._active_loans.remove(loan)

    @property
    def loans(self):
        """Повертає журнал усіх позик."""
        return tuple(self._loans)


if __name__ == "__main__":
    library = Library()

    book = Book("Кобзар", "Тарас Шевченко")
    member = Member("Іван")

    library.add_book(book)
    library.register(member)

    loan = library.lend(member, "Кобзар")

    print("Книгу видано:", loan.book.title)
    print("Доступна:", book.available)

    library.return_book(loan)

    print("Після повернення:", book.available)
