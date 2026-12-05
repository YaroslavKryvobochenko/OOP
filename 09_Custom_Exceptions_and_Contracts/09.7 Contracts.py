from functools import wraps
from math import isqrt as math_isqrt


class ContractBaseError(Exception):
    """Базовий виняток для помилок контрактів."""


class ContractError(ContractBaseError):
    """Виняток при порушенні умови контракту."""

    def __init__(self, message):
        self.message = message
        super().__init__(message)


def requires(pred, msg):
    """Перевіряє умову перед викликом функції."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError(msg)

            return fn(*args, **kwargs)

        return wrapper

    return decorator


def ensures(pred, msg):
    """Перевіряє результат після виконання функції."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)

            if not pred(result, *args, **kwargs):
                raise ContractError(msg)

            return result

        return wrapper

    return decorator


@requires(
    lambda n: isinstance(n, int) and not isinstance(n, bool) and n >= 0,
    "Число має бути невід'ємним цілим"
)
@ensures(
    lambda r, n: r * r <= n < (r + 1) * (r + 1),
    "Результат не є цілим квадратним коренем"
)
def isqrt(n):
    """Повертає цілу частину квадратного кореня числа."""
    return math_isqrt(n)


class Stack:
    """Стек із перевіркою передумови для операції pop."""

    def __init__(self):
        self.__items = []

    def push(self, item):
        """Додає елемент у стек."""
        self.__items.append(item)

    @requires(
        lambda self: self.size() > 0,
        "Не можна видалити елемент із порожнього стека"
    )
    def pop(self):
        """Видаляє та повертає верхній елемент."""
        return self.__items.pop()

    def size(self):
        """Повертає кількість елементів."""
        return len(self.__items)


if __name__ == "__main__":
    print("Корінь із 25:", isqrt(25))
    print("Корінь із 30:", isqrt(30))

    stack = Stack()
    stack.push("Python")

    print("Видалено:", stack.pop())
