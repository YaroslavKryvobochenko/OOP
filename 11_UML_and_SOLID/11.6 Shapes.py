from dataclasses import dataclass
from abc import ABC, abstractmethod


class Shape(ABC):
    """Спільний інтерфейс геометричних фігур."""

    @property
    @abstractmethod
    def area(self):
        pass


@dataclass(frozen=True)
class Rectangle(Shape):
    """Прямокутник."""

    width: float
    height: float

    @property
    def area(self):
        return self.width * self.height


@dataclass(frozen=True)
class Square(Shape):
    """Квадрат."""

    side: float

    @property
    def area(self):
        return self.side ** 2


def stretch(shape):
    """Повертає площу переданої фігури."""
    return shape.area


if __name__ == "__main__":
    rectangle = Rectangle(5, 4)
    square = Square(5)

    print(stretch(rectangle))
    print(stretch(square))
