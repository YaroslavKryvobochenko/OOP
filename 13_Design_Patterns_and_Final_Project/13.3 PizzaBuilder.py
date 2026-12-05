
from dataclasses import dataclass


@dataclass(frozen=True)
class Pizza:
    """Готова незмінна піца."""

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
        """Встановлює розмір піци."""
        if not value:
            raise ValueError("Вкажіть розмір")
        self._size = value
        return self

    def sauce(self, value):
        """Встановлює соус."""
        if not value:
            raise ValueError("Вкажіть соус")
        self._sauce = value
        return self

    def topping(self, value):
        """Додає начинку."""
        if not value:
            raise ValueError("Вкажіть начинку")
        self._toppings.append(value)
        return self

    def build(self):
        """Створює готову піцу."""
        if not self._size or not self._sauce:
            raise ValueError("Не вказано розмір або соус")

        return Pizza(
            self._size,
            self._sauce,
            tuple(self._toppings)
        )


class PizzaDirector:
    """Створює піцу за готовими рецептами."""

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


# Розширення: новий рецепт
class PizzaRecipes:
    """Додаткові рецепти."""

    @staticmethod
    def vegetarian():
        return (
            PizzaBuilder()
            .size("велика")
            .sauce("томатний")
            .topping("гриби")
            .topping("перець")
            .build()
        )


# Приклад роботи
pizza = PizzaDirector.margherita()
cheese = PizzaDirector.cheese()
vegetarian = PizzaRecipes.vegetarian()

print("Піца:", pizza)
print("Сирна піца:", cheese)
print("Вегетаріанська піца:", vegetarian)
