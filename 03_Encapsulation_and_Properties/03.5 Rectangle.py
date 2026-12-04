class Rectangle:
    """Клас для роботи з прямокутником."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self.width = width
        self.height = height

    @property
    def width(self):
        """Повертає ширину."""
        return self._width

    @width.setter
    def width(self, value):
        """Перевіряє та встановлює ширину."""
        if value <= 0:
            raise ValueError("Ширина повинна бути додатною")

        self._width = value

    @property
    def height(self):
        """Повертає висоту."""
        return self._height

    @height.setter
    def height(self, value):
        """Перевіряє та встановлює висоту."""
        if value <= 0:
            raise ValueError("Висота повинна бути додатною")

        self._height = value

    @property
    def area(self):
        """Обчислює площу."""
        return self._width * self._height

    @property
    def perimeter(self):
        """Обчислює периметр."""
        return 2 * (self._width + self._height)


if __name__ == "__main__":
    прямокутник1 = Rectangle(5, 10)
    прямокутник2 = Rectangle(4, 4)

    print("Площа:", прямокутник1.area)
    print("Периметр:", прямокутник1.perimeter)

    print("Площа другого:", прямокутник2.area)
    print("Периметр другого:", прямокутник2.perimeter)
