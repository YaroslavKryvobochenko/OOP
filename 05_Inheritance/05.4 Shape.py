class Shape:
    """Базовий клас геометричної фігури."""

    def area(self):
        """Повертає площу фігури."""
        raise NotImplementedError("Метод потрібно перевизначити")


class Rectangle(Shape):
    """Клас прямокутника."""

    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути більшими за нуль")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    """Клас квадрата."""

    def __init__(self, side):
        super().__init__(side, side)


if __name__ == "__main__":
    rectangle = Rectangle(5, 3)
    square = Square(4)

    print("Площа прямокутника:", rectangle.area())
    print("Площа квадрата:", square.area())
