import math


class Complex:
    """Комплексне число."""

    def __init__(self, real, imag=0):
        if not isinstance(real, (int, float)) or isinstance(real, bool):
            raise ValueError("Дійсна частина має бути числом")

        if not isinstance(imag, (int, float)) or isinstance(imag, bool):
            raise ValueError("Уявна частина має бути числом")

        self.real = real
        self.imag = imag

    def __str__(self):
        if self.imag < 0:
            return f"{self.real} - {abs(self.imag)}i"
        return f"{self.real} + {self.imag}i"

    def __repr__(self):
        return f"Complex({self.real}, {self.imag})"

    def __add__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            other = Complex(other)

        if not isinstance(other, Complex):
            return NotImplemented

        return Complex(
            self.real + other.real,
            self.imag + other.imag
        )

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            other = Complex(other)

        if not isinstance(other, Complex):
            return NotImplemented

        return Complex(
            self.real - other.real,
            self.imag - other.imag
        )

    def __rsub__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Complex(other) - self
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            other = Complex(other)

        if not isinstance(other, Complex):
            return NotImplemented

        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real

        return Complex(real, imag)

    def __rmul__(self, other):
        return self * other

    def __abs__(self):
        return math.hypot(self.real, self.imag)

    def conjugate(self):
        """Повертає спряжене комплексне число."""
        return Complex(self.real, -self.imag)

    def __eq__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            other = Complex(other)

        if not isinstance(other, Complex):
            return NotImplemented

        return self.real == other.real and self.imag == other.imag


if __name__ == "__main__":
    a = Complex(2, 3)
    b = Complex(1, 4)

    print("a =", a)
    print("b =", b)
    print("a + b =", a + b)
    print("a - b =", a - b)
    print("a * b =", a * b)
    print("a + 2 =", a + 2)
    print("2 + a =", 2 + a)
    print("|a| =", abs(a))
    print("Спряжене число:", a.conjugate())
