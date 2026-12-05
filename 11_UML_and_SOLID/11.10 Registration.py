from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class User:
    """Дані користувача."""

    name: str
    email: str


class Validator(ABC):
    """Інтерфейс перевірки користувача."""

    @abstractmethod
    def validate(self, user):
        pass


class NameValidator(Validator):
    """Перевіряє ім'я користувача."""

    def validate(self, user):
        if not user.name.strip():
            raise ValueError("Ім'я не може бути порожнім")


class EmailValidator(Validator):
    """Перевіряє електронну пошту."""

    def validate(self, user):
        if "@" not in user.email:
            raise ValueError("Некоректна електронна пошта")


class UserRepository(ABC):
    """Інтерфейс збереження користувачів."""

    @abstractmethod
    def save(self, user):
        pass


class Notifier(ABC):
    """Інтерфейс надсилання повідомлень."""

    @abstractmethod
    def send(self, message):
        pass


class InMemoryRepository(UserRepository):
    """Зберігає користувачів у пам'яті."""

    def __init__(self):
        self.users = []

    def save(self, user):
        self.users.append(user)


class FakeNotifier(Notifier):
    """Зберігає повідомлення для тестування."""

    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)


class RegistrationService:
    """Сервіс реєстрації користувачів."""

    def __init__(self, validators, repository, notifier):
        self.validators = validators
        self.repository = repository
        self.notifier = notifier

    def register(self, user):
        """Перевіряє, зберігає та реєструє користувача."""
        for validator in self.validators:
            validator.validate(user)

        self.repository.save(user)

        self.notifier.send(
            f"Користувача {user.name} зареєстровано"
        )

        return user


# Нове правило можна додати окремо.
class EmailDomainValidator(Validator):
    """Перевіряє домен електронної пошти."""

    def validate(self, user):
        if not user.email.endswith(".com"):
            raise ValueError("Потрібна пошта з доменом .com")


if __name__ == "__main__":
    validators = [
        NameValidator(),
        EmailValidator()
    ]

    repository = InMemoryRepository()
    notifier = FakeNotifier()

    service = RegistrationService(
        validators,
        repository,
        notifier
    )

    user = User("Іван", "ivan@example.com")

    service.register(user)

    print(repository.users)
    print(notifier.messages)
