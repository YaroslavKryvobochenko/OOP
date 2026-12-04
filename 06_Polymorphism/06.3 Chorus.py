class Duck:
    """Клас качки."""

    def quote(self):
        """Повертає фразу качки."""
        return "Кря-кря!"


class Robot:
    """Клас робота."""

    def quote(self):
        """Повертає фразу робота."""
        return "Біп-біп!"


class Person:
    """Клас людини."""

    def quote(self):
        """Повертає фразу людини."""
        return "Привіт!"


def chorus(objs):
    """Збирає фрази об'єктів, які мають метод quote()."""
    result = []

    for obj in objs:
        if hasattr(obj, "quote") and callable(obj.quote):
            result.append(obj.quote())

    return result


if __name__ == "__main__":
    objects = [
        Duck(),
        Robot(),
        Person(),
        "Звичайний текст"
    ]

    for phrase in chorus(objects):
        print(phrase)
