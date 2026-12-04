import math


class Point:
    """Клас для представлення точки на площині."""

    def __init__(self, x, y):
        """Створює точку з координатами x та y."""
        self.x = x
        self.y = y

    def distance_to(self, other):
        """Обчислює відстань до іншої точки."""
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )

    def move(self, dx, dy):
        """Переміщує точку на задану відстань."""
        self.x += dx
        self.y += dy

    def is_origin(self):
        """Перевіряє, чи знаходиться точка в початку координат."""
        return self.x == 0 and self.y == 0


# Приклад використання
point1 = Point(0, 0)
point2 = Point(3, 4)
point3 = Point(5, 2)

print("Відстань:", point1.distance_to(point2))

point2.move(1, 2)
print("Нові координати:", point2.x, point2.y)

print("Точка в початку координат:", point1.is_origin())
