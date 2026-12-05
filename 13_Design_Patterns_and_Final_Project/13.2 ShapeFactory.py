
class Circle:
    """Коло."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Повертає площу кола."""
        return 3.14 * self.radius ** 2


class Rectangle:
    """Прямокутник."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Повертає площу прямокутника."""
        return self.width * self.height


class Square:
    """Квадрат."""

    def __init__(self, side):
        self.side = side

    def area(self):
        """Повертає площу квадрата."""
        return self.side ** 2


class ShapeFactory:
    """Factory — створює фігури через реєстр."""

    creators = {
        "circle": Circle,
        "rect": Rectangle,
        "square": Square
    }

    @classmethod
    def register(cls, kind, creator):
        """Реєструє новий тип фігури."""
        cls.creators[kind] = creator

    @classmethod
    def create(cls, kind, *args):
        """Створює фігуру за назвою."""
        if kind not in cls.creators:
            raise ValueError("Невідомий тип фігури")

        return cls.creators[kind](*args)


# Розширення: додаємо трикутник без зміни фабрики
class Triangle:
    """Трикутник."""

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        """Повертає площу трикутника."""
        return self.base * self.height / 2


ShapeFactory.register("triangle", Triangle)
