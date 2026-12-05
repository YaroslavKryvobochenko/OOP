from abc import ABC, abstractmethod


class OrderRepository(ABC):
    """Інтерфейс для роботи із замовленнями."""

    @abstractmethod
    def save(self, order):
        pass


class Notifier(ABC):
    """Інтерфейс для надсилання повідомлень."""

    @abstractmethod
    def send(self, message):
        pass


class InMemoryRepository(OrderRepository):
    """Зберігає замовлення у пам'яті."""

    def __init__(self):
        self.orders = []

    def save(self, order):
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Зберігає повідомлення для тестування."""

    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)


class OrderService:
    """Сервіс оформлення замовлень."""

    def __init__(self, repository, notifier):
        self.repository = repository
        self.notifier = notifier

    def create_order(self, order):
        """Зберігає замовлення та надсилає повідомлення."""
        self.repository.save(order)

        self.notifier.send(
            f"Замовлення створено: {order}"
        )

        return order


if __name__ == "__main__":
    repository = InMemoryRepository()
    notifier = FakeNotifier()

    service = OrderService(repository, notifier)
    service.create_order("Замовлення №1")

    print(repository.orders)
    print(notifier.messages)
