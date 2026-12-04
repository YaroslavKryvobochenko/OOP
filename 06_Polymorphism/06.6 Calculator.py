from functools import singledispatch


@singledispatch
def describe(value):
    """Повертає опис об'єкта за його типом."""
    return f"Невідомий тип: {value}"


@describe.register
def _(value: int):
    """Описує ціле число."""
    return f"Ціле число: {value}"


@describe.register
def _(value: float):
    """Описує дробове число."""
    return f"Дробове число: {value}"


@describe.register
def _(value: str):
    """Описує рядок."""
    return f"Рядок: {value}"


@describe.register
def _(value: list):
    """Описує список."""
    return f"Список з {len(value)} елементів"


@describe.register
def _(value: dict):
    """Описує словник."""
    return f"Словник з {len(value)} елементів"


class Calculator:
    """Калькулятор для чисел і рядків."""

    def add(self, *args):
        """Додає числа або об'єднує рядки."""
        if not args:
            return 0

        result = args[0]

        for value in args[1:]:
            result += value

        return result


if __name__ == "__main__":
    values = [10, 2.5, "Привіт", [1, 2], {"a": 1}]

    for value in values:
        print(describe(value))

    calculator = Calculator()

    print(calculator.add(2, 3, 5))
    print(calculator.add("Добрий ", "день"))
