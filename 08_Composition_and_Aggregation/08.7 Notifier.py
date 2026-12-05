from abc import ABC, abstractmethod


class Transport(ABC):
    """Абстрактний інтерфейс транспорту повідомлень."""

    @abstractmethod
    def send(self, message):
        """Надсилає повідомлення."""
        pass


class SmtpTransport(Transport):
    """Транспорт для надсилання повідомлень через SMTP."""

    def send(self, message):
        print(f"SMTP: {message}")


class FakeTransport(Transport):
    """Тестовий транспорт. Зберігає надіслані повідомлення."""

    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)


class Notifier:
    """Сповіщувач. Агрегація: отримує готовий Transport ззовні."""

    def __init__(self, transport):
        if not isinstance(transport, Transport):
            raise TypeError("Потрібен об'єкт Transport")

        self.__transport = transport

    def notify(self, message):
        """Надсилає сповіщення через переданий транспорт."""
        self.__transport.send(message)


if __name__ == "__main__":
    transport = FakeTransport()
    notifier = Notifier(transport)

    notifier.notify("Замовлення оформлено")
    notifier.notify("Замовлення відправлено")

    print(transport.messages)
