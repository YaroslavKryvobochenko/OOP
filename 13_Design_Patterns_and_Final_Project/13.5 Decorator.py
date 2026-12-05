
from abc import ABC, abstractmethod


class Beverage(ABC):
    """Інтерфейс напою."""

    @abstractmethod
    def cost(self):
        pass

    @abstractmethod
    def description(self):
        pass


class Espresso(Beverage):
    """Еспресо."""

    def cost(self):
        return 40

    def description(self):
        return "Еспресо"


class Tea(Beverage):
    """Чай."""

    def cost(self):
        return 30

    def description(self):
        return "Чай"


class BeverageDecorator(Beverage):
    """Базовий декоратор напою."""

    def __init__(self, beverage):
        self.beverage = beverage


class Milk(BeverageDecorator):
    """Додає молоко."""

    def cost(self):
        return self.beverage.cost() + 10

    def description(self):
        return self.beverage.description() + ", молоко"


class Sugar(BeverageDecorator):
    """Додає цукор."""

    def cost(self):
        return self.beverage.cost() + 3

    def description(self):
        return self.beverage.description() + ", цукор"


class Caramel(BeverageDecorator):
    """Додає карамель."""

    def cost(self):
        return self.beverage.cost() + 8

    def description(self):
        return self.beverage.description() + ", карамель"


# Приклад роботи
coffee = Milk(Sugar(Espresso()))
tea = Caramel(Milk(Tea()))

print(coffee.description(), "-", coffee.cost(), "грн")
print(tea.description(), "-", tea.cost(), "грн")
