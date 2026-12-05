from abc import ABC, abstractmethod


class Logger(ABC):
    """Абстрактний інтерфейс логера."""

    @abstractmethod
    def log(self, level, msg):
        """Записує повідомлення."""
        pass


class ListLogger(Logger):
    """Логер, який зберігає повідомлення у списку."""

    def __init__(self):
        self.messages = []

    def log(self, level, msg):
        self.messages.append(f"[{level}] {msg}")


class StreamLogger(Logger):
    """Логер, який записує повідомлення у потік."""

    def __init__(self, stream):
        self.stream = stream

    def log(self, level, msg):
        self.stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """Логер, який нічого не записує."""

    def log(self, level, msg):
        pass


class OrderService:
    """Сервіс оформлення замовлень."""

    def __init__(self, logger):
        self.logger = logger

    def place_order(self, amount):
        """Оформлює замовлення та записує результат."""
        if amount <= 0:
            self.logger.log("ERROR", "Некоректна сума замовлення")
            return False

        self.logger.log("INFO", f"Замовлення на {amount} грн успішне")
        return True


if __name__ == "__main__":
    logger = ListLogger()
    service = OrderService(logger)

    service.place_order(500)
    service.place_order(-10)

    for message in logger.messages:
        print(message)
