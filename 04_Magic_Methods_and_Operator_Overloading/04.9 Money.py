class Money:
    """Грошова сума в копійках."""

    def __init__(self, kopecks, currency="UAH"):
        if not isinstance(kopecks, int) or isinstance(kopecks, bool):
            raise ValueError("Копійки мають бути цілим числом")

        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("Вкажіть валюту")

        self.kopecks = kopecks
        self.currency = currency.strip()

    def __str__(self):
        return f"{self.kopecks / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.kopecks}, '{self.currency}')"

    def _check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError("Валюти мають збігатися")

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(
            self.kopecks + other.kopecks,
            self.currency
        )

    def __radd__(self, other):
        if other == 0:
            return Money(self.kopecks, self.currency)

        return NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(
            self.kopecks - other.kopecks,
            self.currency
        )

    def __mul__(self, number):
        if not isinstance(number, (int, float)) or isinstance(number, bool):
            return NotImplemented

        return Money(round(self.kopecks * number), self.currency)

    def __rmul__(self, number):
        return self * number

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.kopecks == other.kopecks
            and self.currency == other.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)
        return self.kopecks < other.kopecks

    def __bool__(self):
        return self.kopecks != 0


if __name__ == "__main__":
    a = Money(1500)
    b = Money(2500)

    print("a =", a)
    print("b =", b)
    print("a + b =", a + b)
    print("b - a =", b - a)
    print("a * 2 =", a * 2)
    print("Сума =", sum([a, b]))
