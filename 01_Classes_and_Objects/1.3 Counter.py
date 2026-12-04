class Counter:
    """Клас простого лічильника."""

    def __init__(self):
        self.count = 0

    def increment(self):
        """Збільшує значення лічильника."""
        self.count += 1

    def decrement(self):
        """Зменшує значення лічильника."""
        if self.count > 0:
            self.count -= 1

    def reset(self):
        """Скидає лічильник."""
        self.count = 0

    def value(self):
        """Повертає поточне значення."""
        return self.count


if __name__ == "__main__":
    лічильник = Counter()

    лічильник.increment()
    лічильник.increment()

    print("Значення:", лічильник.value())

    лічильник.decrement()
    print("Після зменшення:", лічильник.value())

    лічильник.reset()
    print("Після скидання:", лічильник.value())
