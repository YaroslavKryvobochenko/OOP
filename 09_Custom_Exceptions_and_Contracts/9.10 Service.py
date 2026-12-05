class ServiceBaseError(Exception):
    """Базовий виняток для помилок сервісу."""


class NotFoundError(ServiceBaseError):
    """Виняток, коли запис не знайдено."""

    def __init__(self, item_id):
        self.item_id = item_id
        super().__init__(f"Запис {item_id} не знайдено")


class UserNotFoundError(ServiceBaseError):
    """Виняток, коли користувача не знайдено."""

    def __init__(self, user_id):
        self.user_id = user_id
        super().__init__(f"Користувача {user_id} не знайдено")


class BatchError(ServiceBaseError):
    """Виняток зі списком помилок пакетної обробки."""

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"Під час обробки виникло помилок: {len(errors)}")


class Repository:
    """Сховище користувачів."""

    def __init__(self, data=None):
        self.data = data if data is not None else {}

    def get(self, item_id):
        """Повертає користувача або кидає NotFoundError."""
        if item_id not in self.data:
            raise NotFoundError(item_id)

        return self.data[item_id]


class UserService:
    """Сервіс користувачів, який працює через Repository."""

    def __init__(self, repository):
        self.repository = repository

    def get_user(self, user_id):
        """Шукає користувача та перетворює помилку репозиторію."""
        try:
            return self.repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def process_all(items, fn):
    """Обробляє всі елементи та збирає помилки."""
    results = []
    errors = []

    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)

    if errors:
        raise BatchError(errors)

    return results


if __name__ == "__main__":
    repository = Repository({
        1: "Олена",
        2: "Іван"
    })

    service = UserService(repository)

    print(service.get_user(1))

    try:
        service.get_user(10)
    except UserNotFoundError as error:
        print(error)
        print("Початкова помилка:", error.__cause__)

    def double(value):
        """Подвоює число, але не обробляє від'ємні значення."""
        if value < 0:
            raise ValueError("Число не може бути від'ємним")

        return value * 2

    try:
        print(process_all([1, 2, -3, 4], double))
    except BatchError as error:
        print("Кількість помилок:", len(error.errors))
