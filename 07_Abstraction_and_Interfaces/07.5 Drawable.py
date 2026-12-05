from typing import Protocol


class Drawable(Protocol):
    """Протокол об'єкта, який можна намалювати."""

    def draw(self):
        """Повертає результат малювання."""
        ...


class Circle:
    """Коло, яке можна намалювати."""

    def __init__(self, radius):
        self.radius = radius

    def draw(self):
        return f"Малюємо коло радіусом {self.radius}"


class Label:
    """Текстова мітка."""

    def __init__(self, text):
        self.text = text

    def draw(self):
        return f"Малюємо текст: {self.text}"


class Person:
    """Звичайна людина без методу draw()."""

    def __init__(self, name):
        self.name = name


def render_all(items):
    """Малює лише об'єкти з методом draw()."""
    result = []

    for item in items:
        if callable(getattr(item, "draw", None)):
            result.append(item.draw())

    return result


if __name__ == "__main__":
    objects = [
        Circle(5),
        Label("Привіт!"),
        Person("Іван")
    ]

    for result in render_all(objects):
        print(result)
