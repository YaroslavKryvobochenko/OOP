class Money:
    """Клас для роботи з грошима."""

    def __init__(self, kopecks):
        """Створює суму в копійках."""
        if not isinstance(kopecks, int):
            raise ValueError("Копійки повинні бути цілим числом")

        self.kopecks = kopecks

    @classmethod
    def from_float(cls, amount):
        """Створює суму з числа."""
        return cls(round(amount * 100))

    @classmethod
    def from_string(cls, amount):
        """Створює суму з тексту."""
        try:
            parts = amount.split(".")

            if len(parts) > 2:
                raise ValueError

            hryvnias = int(parts[0])

            if len(parts) == 1:
                kopecks = 0
            else:
                if len(parts[1]) > 2 or not parts[1].isdigit():
                    raise ValueError

                kopecks = int(parts[1].ljust(2, "0"))

            return cls(hryvnias * 100 + kopecks)

        except (ValueError, AttributeError):
            raise ValueError("Неправильний формат суми")

    def to_float(self):
        """Повертає суму у гривнях."""
        return self.kopecks / 100

    def __str__(self):
        """Повертає суму у форматі гривень."""
        return f"{self.kopecks // 100}.{self.kopecks % 100:02d} грн"


if __name__ == "__main__":
    гроші1 = Money(1250)
    гроші2 = Money.from_float(25.50)
    гроші3 = Money.from_string("12.50")

    print(гроші1)
    print(гроші2)
    print(гроші3)
    print("Числом:", гроші1.to_float())
