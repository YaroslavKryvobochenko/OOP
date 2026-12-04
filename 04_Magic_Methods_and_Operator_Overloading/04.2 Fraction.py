from math import gcd
from functools import total_ordering


@total_ordering
class Fraction:
    """Звичайний дріб."""

    def __init__(self, numerator, denominator=1):
        if not isinstance(numerator, int) or isinstance(numerator, bool):
            raise ValueError("Чисельник має бути цілим числом")
        if not isinstance(denominator, int) or isinstance(denominator, bool):
            raise ValueError("Знаменник має бути цілим числом")
        if denominator == 0:
            raise ValueError("Знаменник не може бути нулем")

        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        divisor = gcd(numerator, denominator)

        self.numerator = numerator // divisor
        self.denominator = denominator // divisor

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        n = self.numerator * other.denominator
        n += other.numerator * self.denominator
        d = self.denominator * other.denominator

        return Fraction(n, d)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        n = self.numerator * other.denominator
        n -= other.numerator * self.denominator
        d = self.denominator * other.denominator

        return Fraction(n, d)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return Fraction(
            self.numerator * other.numerator,
            self.denominator * other.denominator
        )

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        if other.numerator == 0:
            raise ZeroDivisionError("Не можна ділити на нуль")

        return Fraction(
            self.numerator * other.denominator,
            self.denominator * other.numerator
        )

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (
            self.numerator == other.numerator
            and self.denominator == other.denominator
        )

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (
            self.numerator * other.denominator
            < other.numerator * self.denominator
        )

    def __float__(self):
        return self.numerator / self.denominator


if __name__ == "__main__":
    a = Fraction(1, 2)
    b = Fraction(2, 4)

    print("a =", a)
    print("b =", b)
    print("a + b =", a + b)
    print("a * b =", a * b)
    print("a == b:", a == b)
    print("float(a) =", float(a))
