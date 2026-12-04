import math


class Point:
    """Клас для роботи з точкою."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        """Обчислює відстань до іншої точки."""
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )

    def move(self, dx, dy):
        """Переміщує точку."""
        self.x += dx
        self.y += dy

    def is_origin(self):
        """Перевіряє, чи точка знаходиться в початку координат."""
        return self.x == 0 and self.y == 0


if __name__ == "__main__":
    точка1 = Point(0, 0)
    точка2 = Point(3, 4)

    print("Відстань:", точка1.distance_to(точка2))

    точка2.move(1, 2)
    print("Нові координати:", точка2.x, точка2.y)

    print("Початок координат:", точка1.is_origin())
