import copy


class TransactionError(Exception):
    """Базовий виняток для помилок транзакцій."""


class Database:
    """Проста база даних, яка зберігає дані у словнику."""

    def __init__(self):
        self.data = {}


class Transaction:
    """Менеджер контексту для транзакції з можливістю відкату."""

    def __init__(self, db):
        self.db = db
        self.__backup = None

    def __enter__(self):
        """Зберігає копію даних перед початком транзакції."""
        self.__backup = copy.deepcopy(self.db.data)
        return self.db

    def __exit__(self, exc_type, exc_value, traceback):
        """Відновлює дані при помилці та не пригнічує виняток."""
        if exc_type is not None:
            self.db.data = self.__backup

        return False


if __name__ == "__main__":
    db = Database()
    db.data = {"name": "Олена", "balance": 100}

    with Transaction(db):
        db.data["balance"] = 200

    print("Після успішної транзакції:", db.data)

    try:
        with Transaction(db):
            db.data["balance"] = 500
            raise ValueError("Помилка операції")
    except ValueError:
        print("Транзакцію скасовано")

    print("Після відкату:", db.data)
