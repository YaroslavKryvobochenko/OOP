class Rectangle:
    """Клас для роботи з прямокутником."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Обчислює площу."""
        return self.width * self.height

    def perimeter(self):
        """Обчислює периметр."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Перевіряє, чи є прямокутник квадратом."""
        return self.width == self.height


if __name__ == "__main__":
    прямокутник = Rectangle(5, 3)
    квадрат = Rectangle(4, 4)

    print("Площа:", прямокутник.area())
    print("Периметр:", прямокутник.perimeter())
    print("Це квадрат:", квадрат.is_square())
