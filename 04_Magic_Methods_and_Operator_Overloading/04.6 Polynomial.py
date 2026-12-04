class Polynomial:
    """Многочлен із коефіцієнтами від a0."""

    def __init__(self, coefficients):
        if not isinstance(coefficients, (list, tuple)) or len(coefficients) == 0:
            raise ValueError("Потрібно передати коефіцієнти")

        for value in coefficients:
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError("Коефіцієнти мають бути числами")

        self.coefficients = list(coefficients)

        while len(self.coefficients) > 1 and self.coefficients[-1] == 0:
            self.coefficients.pop()

    @property
    def degree(self):
        """Повертає степінь многочлена."""
        if self.coefficients == [0]:
            return 0
        return len(self.coefficients) - 1

    def __str__(self):
        parts = []

        for power, coefficient in enumerate(self.coefficients):
            if coefficient == 0:
                continue

            if power == 0:
                parts.append(str(coefficient))
            elif power == 1:
                parts.append(f"{coefficient}x")
            else:
                parts.append(f"{coefficient}x^{power}")

        if not parts:
            return "0"

        return " + ".join(parts).replace("+ -", "- ")

    def __repr__(self):
        return f"Polynomial({self.coefficients!r})"

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        length = max(len(self.coefficients), len(other.coefficients))
        result = []

        for i in range(length):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a + b)

        return Polynomial(result)

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        result = [0] * (len(self.coefficients) + len(other.coefficients) - 1)

        for i in range(len(self.coefficients)):
            for j in range(len(other.coefficients)):
                result[i + j] += self.coefficients[i] * other.coefficients[j]

        return Polynomial(result)

    def __call__(self, x):
        """Обчислює значення многочлена."""
        if not isinstance(x, (int, float)) or isinstance(x, bool):
            raise ValueError("x має бути числом")

        result = 0

        for power, coefficient in enumerate(self.coefficients):
            result += coefficient * (x ** power)

        return result


if __name__ == "__main__":
    a = Polynomial([1, 0, 2])
    b = Polynomial([2, 1])

    print("a =", a)
    print("b =", b)
    print("a + b =", a + b)
    print("a * b =", a * b)
    print("a(2) =", a(2))
    print("Степінь a:", a.degree)
