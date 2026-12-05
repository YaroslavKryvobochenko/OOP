from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Абстрактний клас геометричної фігури."""

    @abstractmethod
    def area(self):
        """Повертає площу фігури."""
        pass

    @abstractmethod
    def perimeter(self):
        """Повертає периметр фігури."""
        pass

    def describe(self):
        """Повертає опис фігури."""
        return (
            f"Площа: {self.area()}, "
            f"периметр: {self.perimeter()}"
        )


class Rect(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Розміри мають бути додатними")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радіус має бути додатним")

        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


if __name__ == "__main__":
    shapes = [
        Rect(4, 5),
        Circle(3)
    ]

    for shape in shapes:
        print(shape.describe())
