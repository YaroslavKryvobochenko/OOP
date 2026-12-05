class ResultBaseError(Exception):
    """Базовий виняток для помилок Result."""


class ResultError(ResultBaseError):
    """Виняток при спробі отримати значення з помилкового Result."""

    def __init__(self, error):
        self.error = error
        super().__init__(str(error))


class Result:
    """Зберігає успішне значення або помилку."""

    def __init__(self, value=None, error=None):
        self.__value = value
        self.__error = error
        self.__ok = error is None

    @classmethod
    def ok(cls, value):
        """Створює успішний результат."""
        return cls(value=value)

    @classmethod
    def err(cls, error):
        """Створює результат із помилкою."""
        return cls(error=error)

    def is_ok(self):
        """Перевіряє, чи результат успішний."""
        return self.__ok

    def map(self, fn):
        """Застосовує функцію до успішного значення."""
        if not self.__ok:
            return self

        try:
            return Result.ok(fn(self.__value))
        except Exception as error:
            return Result.err(error)

    def unwrap(self):
        """Повертає значення або кидає ResultError."""
        if not self.__ok:
            raise ResultError(self.__error)

        return self.__value

    def unwrap_or(self, default):
        """Повертає значення або запасне значення."""
        if self.__ok:
            return self.__value

        return default


def safe_div(a, b):
    """Ділить два числа та повертає Result."""
    try:
        return Result.ok(a / b)
    except ZeroDivisionError as error:
        return Result.err(error)


def parse_int(s):
    """Перетворює рядок на ціле число та повертає Result."""
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as error:
        return Result.err(error)


if __name__ == "__main__":
    print("Ділення:", safe_div(10, 2).unwrap())
    print("Перетворення:", parse_int("123").unwrap())

    result = safe_div(10, 0)

    print("Успіх:", result.is_ok())
    print("Запасне значення:", result.unwrap_or(0))
