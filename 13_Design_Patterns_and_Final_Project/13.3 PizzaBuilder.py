
from dataclasses import dataclass


@dataclass(frozen=True)
class Pizza:
    """Builder — готова незмінна піца."""

    size: str
    sauce: str
    toppings: tuple


class PizzaBuilder:
    """Поступово створює піцу."""

    def __init__(self):
        self._size = None
        self._sauce = None
        self._toppings = []

    def size(self, value):
        """Встановлює розмір."""
        self._size = value
        return self

    def sauce(self, value):
        """Встановлює соус."""
        self._sauce = value
        return self

    def topping(self, value):
        """Додає начинку."""
        self._toppings.append(value)
        return self

    def build(self):
        """Створює піцу після перевірки параметрів."""
        if not self._size:
            raise ValueError("Не вказано розмір")

        if not self._sauce:
            raise ValueError("Не вказано соус")

        return Pizza(
            self._size,
            self._sauce,
            tuple(self._toppings)
        )


class PizzaDirector:
    """Director — створює піцу за готовими рецептами."""

    @staticmethod
    def margherita():
        return (
            PizzaBuilder()
            .size("середня")
            .sauce("томатний")
            .topping("сир")
            .topping("помідори")
            .build()
        )

    @staticmethod
    def cheese():
        return (
            PizzaBuilder()
            .size("велика")
            .sauce("вершковий")
            .topping("моцарела")
            .topping("чедер")
            .build()
        )
