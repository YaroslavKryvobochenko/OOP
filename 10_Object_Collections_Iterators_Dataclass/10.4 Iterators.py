class Fibonacci:
    """Ітератор перших n чисел Фібоначчі."""

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n має бути невід'ємним цілим числом")

        self.n = n
        self.count = 0
        self.a = 0
        self.b = 1

    def __iter__(self):
        """Повертає сам ітератор."""
        return self

    def __next__(self):
        """Повертає наступне число Фібоначчі."""
        if self.count >= self.n:
            raise StopIteration

        value = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1

        return value


class Countdown:
    """Багаторазово ітерований зворотний відлік."""

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n має бути невід'ємним цілим числом")

        self.n = n

    def __iter__(self):
        """Створює новий обхід від n до 1."""
        for number in range(self.n, 0, -1):
            yield number


if __name__ == "__main__":
    fibonacci = Fibonacci(7)

    print("Фібоначчі:", list(fibonacci))
    print("Повторно:", list(fibonacci))

    countdown = Countdown(5)

    print("Відлік:", list(countdown))
    print("Ще раз:", list(countdown))
