
from abc import ABC, abstractmethod


class Observer(ABC):
    """Інтерфейс спостерігача."""

    @abstractmethod
    def update(self, symbol, price):
        pass


class PriceLogger(Observer):
    """Записує історію зміни цін."""

    def __init__(self):
        self.history = []

    def update(self, symbol, price):
        self.history.append((symbol, price))


class AlertObserver(Observer):
    """Повідомляє про перевищення порогу."""

    def __init__(self, threshold):
        self.threshold = threshold
        self.alerts = []

    def update(self, symbol, price):
        if price > self.threshold:
            self.alerts.append(
                f"{symbol}: ціна {price} перевищила поріг"
            )


class Stock:
    """Акція, яка повідомляє підписників про зміну ціни."""

    def __init__(self, symbol, price):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.symbol = symbol
        self.price = price
        self.observers = []

    def attach(self, observer):
        """Додає спостерігача."""
        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer):
        """Видаляє спостерігача."""
        if observer in self.observers:
            self.observers.remove(observer)

    def set_price(self, price):
        """Змінює ціну та повідомляє спостерігачів."""
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.price = price

        for observer in self.observers:
            observer.update(self.symbol, price)


# Приклад роботи
stock = Stock("AAPL", 100)

logger = PriceLogger()
alert = AlertObserver(120)

stock.attach(logger)
stock.attach(alert)

stock.set_price(110)
stock.set_price(130)

print("Історія цін:", logger.history)
print("Попередження:", alert.alerts)
