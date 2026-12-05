class Book:
    """Книга. Агрегація: існує незалежно від Library та Reader."""

    def __init__(self, title):
        self.title = title


class Library:
    """Бібліотека. Агрегація: зберігає незалежні об'єкти Book."""

    def __init__(self):
        self.__books = {}

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Можна додавати лише Book")

        if book.title in self.__books:
            raise ValueError("Така книга вже є")

        self.__books[book.title] = book

    def remove_book(self, title):
        if title not in self.__books:
            raise KeyError(title)

        return self.__books.pop(title)

    def find_book(self, title):
        return self.__books.get(title)

    def titles(self):
        return tuple(self.__books.keys())


class Reader:
    """Читач. Агрегація: зберігає отримані незалежні книги."""

    def __init__(self, name):
        self.name = name
        self.__books = {}

    def borrow(self, library, title):
        book = library.remove_book(title)
        self.__books[title] = book

    def give_back(self, library, title):
        if title not in self.__books:
            raise KeyError(title)

        book = self.__books.pop(title)
        library.add_book(book)

    def borrowed_books(self):
        return tuple(self.__books.values())


if __name__ == "__main__":
    library = Library()
    reader = Reader("Олена")

    library.add_book(Book("Кобзар"))
    library.add_book(Book("Лісова пісня"))

    reader.borrow(library, "Кобзар")

    print("У бібліотеці:", library.titles())
    print("У читача:", [book.title for book in reader.borrowed_books()])

    del library

    print("Книга після видалення бібліотеки:")
    print(reader.borrowed_books()[0].title)
