
from abc import ABC, abstractmethod


# Factory

class Product:
    """Базовий клас товару."""

    def __init__(self, name, price, vat):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.name = name
        self.price = price
        self.vat = vat

    def total_price(self):
        """Повертає ціну з податком."""
        return self.price * (1 + self.vat)


class Book(Product):
    """Книга з податком 7%."""

    def __init__(self, name, price):
        super().__init__(name, price, 0.07)


class Electronics(Product):
    """Електроніка з податком 20%."""

    def __init__(self, name, price):
        super().__init__(name, price, 0.20)


class ProductFactory:
    """Створює товари за типом."""

    creators = {
        "book": Book,
        "electronics": Electronics
    }

    @classmethod
    def register(cls, name, creator):
        """Додає новий тип товару."""
        cls.creators[name] = creator

    @classmethod
    def create(cls, kind, name, price):
        """Створює товар."""
        if kind not in cls.creators:
            raise ValueError("Невідомий тип товару")

        return cls.creators[kind](name, price)


# Observer

class Observer(ABC):
    """Інтерфейс спостерігача."""

    @abstractmethod
    def update(self, message):
        pass


class CartLogger(Observer):
    """Записує зміни кошика."""

    def __init__(self):
        self.events = []

    def update(self, message):
        self.events.append(message)


class Cart:
    """Кошик товарів."""

    def __init__(self):
        self.products = []
        self.observers = []

    def attach(self, observer):
        """Додає спостерігача."""
        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer):
        """Видаляє спостерігача."""
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, message):
        """Повідомляє всіх спостерігачів."""
        for observer in self.observers:
            observer.update(message)

    def add(self, product):
        """Додає товар."""
        self.products.append(product)
        self.notify("Додано: " + product.name)

    def remove(self, product):
        """Видаляє товар."""
        if product not in self.products:
            raise ValueError("Товар відсутній у кошику")

        self.products.remove(product)
        self.notify("Видалено: " + product.name)

    def total(self):
        """Обчислює загальну вартість."""
        return sum(product.total_price() for product in self.products)


# Strategy

class DiscountStrategy(ABC):
    """Інтерфейс знижки."""

    @abstractmethod
    def apply(self, total):
        pass


class NoDiscount(DiscountStrategy):
    """Без знижки."""

    def apply(self, total):
        return total


class TenPercentDiscount(DiscountStrategy):
    """Знижка 10%."""

    def apply(self, total):
        return total * 0.9


class ShoppingCart:
    """Кошик із можливістю вибору знижки."""

    def __init__(self, cart, strategy=None):
        self.cart = cart
        self.strategy = strategy or NoDiscount()

    def set_strategy(self, strategy):
        """Змінює стратегію знижки."""
        self.strategy = strategy

    def total(self):
        """Повертає суму зі знижкою."""
        return self.strategy.apply(self.cart.total())


# Decorator

class CartDecorator:
    """Базовий декоратор кошика."""

    def __init__(self, cart):
        self.cart = cart

    def total(self):
        return self.cart.total()


class GiftWrapping(CartDecorator):
    """Додає вартість подарункового пакування."""

    def total(self):
        return self.cart.total() + 50


# Command

class Command(ABC):
    """Інтерфейс команди."""

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class AddProductCommand(Command):
    """Команда додавання товару."""

    def __init__(self, cart, product):
        self.cart = cart
        self.product = product

    def execute(self):
        self.cart.add(self.product)

    def undo(self):
        self.cart.remove(self.product)


class RemoveProductCommand(Command):
    """Команда видалення товару."""

    def __init__(self, cart, product):
        self.cart = cart
        self.product = product

    def execute(self):
        self.cart.remove(self.product)

    def undo(self):
        self.cart.add(self.product)


class History:
    """Історія команд кошика."""

    def __init__(self):
        self.done = []
        self.undone = []

    def execute(self, command):
        """Виконує команду."""
        command.execute()
        self.done.append(command)
        self.undone.clear()

    def undo(self):
        """Скасовує останню команду."""
        if not self.done:
            return

        command = self.done.pop()
        command.undo()
        self.undone.append(command)

    def redo(self):
        """Повторює скасовану команду."""
        if not self.undone:
            return

        command = self.undone.pop()
        command.execute()
        self.done.append(command)


# Приклад роботи
book = ProductFactory.create("book", "Python", 100)
phone = ProductFactory.create("electronics", "Phone", 1000)

cart = Cart()
logger = CartLogger()
cart.attach(logger)

history = History()

history.execute(AddProductCommand(cart, book))
history.execute(AddProductCommand(cart, phone))

print("Товари:", [p.name for p in cart.products])
print("Сума без знижки:", round(cart.total(), 2))

shopping_cart = ShoppingCart(cart)
shopping_cart.set_strategy(TenPercentDiscount())

print("Сума зі знижкою:", round(shopping_cart.total(), 2))

gift_cart = GiftWrapping(shopping_cart)
print("З пакуванням:", round(gift_cart.total(), 2))

history.undo()
print("Після скасування:", [p.name for p in cart.products])

history.redo()
print("Після повторення:", [p.name for p in cart.products])

print("Історія змін:", logger.events)
