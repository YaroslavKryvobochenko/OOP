class ReprMixin:
    """Міксин для автоматичного створення repr."""

    def __repr__(self):
        attributes = []

        for name, value in self.__dict__.items():
            attributes.append(f"{name}={value!r}")

        return f"{self.__class__.__name__}({', '.join(attributes)})"


class EqMixin:
    """Міксин для порівняння об'єктів за атрибутами."""

    def __eq__(self, other):
        if type(self) != type(other):
            return NotImplemented

        return self.__dict__ == other.__dict__


class Point(ReprMixin, EqMixin):
    """Клас точки з координатами."""

    def __init__(self, x, y):
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Клас книги."""

    def __init__(self, title, author):
        self.title = title
        self.author = author


if __name__ == "__main__":
    point1 = Point(2, 5)
    point2 = Point(2, 5)

    book = Book("Кобзар", "Тарас Шевченко")

    print(point1)
    print(point1 == point2)
    print(book)
