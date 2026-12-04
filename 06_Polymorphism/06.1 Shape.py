import math


class Shape:
    """Базовий клас геометричної фігури."""

    def area(self):
        """Повертає площу фігури."""
        raise NotImplementedError

    def perimeter(self):
        """Повертає периметр фігури."""
        raise NotImplementedError


class Circle(Shape):
    """Клас кола."""

    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радіус має бути більшим за нуль")

        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Клас прямокутника."""

    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути більшими за нуль")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Triangle(Shape):
    """Клас трикутника."""

    def __init__(self, a, b, c):
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Сторони мають бути більшими за нуль")

        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Такого трикутника не існує")

        self.a = a
        self.b = b
        self.c = c

    def area(self):
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


def total_area(shapes):
    """Повертає суму площ усіх фігур."""
    total = 0

    for shape in shapes:
        total += shape.area()

    return total


def largest(shapes):
    """Повертає фігуру з найбільшою площею."""
    if not shapes:
        return None

    return max(shapes, key=lambda shape: shape.area())


def sort_by_area(shapes):
    """Повертає фігури, відсортовані за площею."""
    return sorted(shapes, key=lambda shape: shape.area())


if __name__ == "__main__":
    shapes = [
        Circle(3),
        Rectangle(4, 5),
        Triangle(3, 4, 5)
    ]

    for shape in shapes:
        print("Площа:", round(shape.area(), 2))
        print("Периметр:", round(shape.perimeter(), 2))

    print("Загальна площа:", round(total_area(shapes), 2))
    print("Найбільша фігура:", largest(shapes).__class__.__name__)
    print("Сортування:", [s.__class__.__name__ for s in sort_by_area(shapes)])
