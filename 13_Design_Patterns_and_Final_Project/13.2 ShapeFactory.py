
class Circle:
    """Коло."""

    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радіус має бути додатним")
        self.radius = radius

    def area(self):
        """Обчислює площу кола."""
        return 3.14 * self.radius ** 2


class Rectangle:
    """Прямокутник."""

    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self):
        """Обчислює площу прямокутника."""
        return self.width * self.height


class Square:
    """Квадрат."""

    def __init__(self, side):
        if side <= 0:
            raise ValueError("Сторона має бути додатною")
        self.side = side

    def area(self):
        """Обчислює площу квадрата."""
        return self.side ** 2


class ShapeFactory:
    """Створює фігури за назвою."""

    creators = {
        "circle": Circle,
        "rectangle": Rectangle,
        "square": Square
    }

    @classmethod
    def register(cls, name, creator):
        """Додає новий тип фігури."""
        cls.creators[name] = creator

    @classmethod
    def create(cls, name, *args):
        """Створює потрібну фігуру."""
        if name not in cls.creators:
            raise ValueError("Невідома фігура")

        return cls.creators[name](*args)


# Розширення фабрики
class Triangle:
    """Трикутник за основою та висотою."""

    def __init__(self, base, height):
        if base <= 0 or height <= 0:
            raise ValueError("Розміри мають бути додатними")
        self.base = base
        self.height = height

    def area(self):
        """Обчислює площу трикутника."""
        return self.base * self.height / 2


ShapeFactory.register("triangle", Triangle)


# Приклад роботи
circle = ShapeFactory.create("circle", 2)
rectangle = ShapeFactory.create("rectangle", 3, 4)
square = ShapeFactory.create("square", 5)
triangle = ShapeFactory.create("triangle", 6, 4)

print("Площа кола:", circle.area())
print("Площа прямокутника:", rectangle.area())
print("Площа квадрата:", square.area())
print("Площа трикутника:", triangle.area())
