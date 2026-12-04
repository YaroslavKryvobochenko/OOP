import math


class Vector:
    """Двовимірний вектор."""

    def __init__(self, x, y):
        if not isinstance(x, (int, float)) or isinstance(x, bool):
            raise ValueError("Координата x має бути числом")
        if not isinstance(y, (int, float)) or isinstance(y, bool):
            raise ValueError("Координата y має бути числом")

        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        if not isinstance(number, (int, float)) or isinstance(number, bool):
            return NotImplemented
        return Vector(self.x * number, self.y * number)

    def __rmul__(self, number):
        return self * number

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def dot(self, other):
        """Обчислює скалярний добуток."""
        if not isinstance(other, Vector):
            raise TypeError("Потрібен інший вектор")
        return self.x * other.x + self.y * other.y


if __name__ == "__main__":
    a = Vector(2, 3)
    b = Vector(1, 4)

    print("a =", a)
    print("b =", b)
    print("a + b =", a + b)
    print("a - b =", a - b)
    print("a * 2 =", a * 2)
    print("2 * a =", 2 * a)
    print("|a| =", abs(a))
    print("Скалярний добуток =", a.dot(b))
