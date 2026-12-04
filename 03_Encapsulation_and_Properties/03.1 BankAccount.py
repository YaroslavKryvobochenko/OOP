class BankAccount:
    """Клас для роботи з банківським рахунком."""

    def __init__(self, owner, balance=0):
        """Створює банківський рахунок."""
        if not owner.strip():
            raise ValueError("Ім'я власника не може бути порожнім")

        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self._owner = owner
        self._balance = balance
        self._history = []

    @property
    def owner(self):
        """Повертає ім'я власника."""
        return self._owner

    @property
    def balance(self):
        """Повертає баланс рахунку."""
        return self._balance

    def deposit(self, amount):
        """Додає гроші на рахунок."""
        if amount <= 0:
            raise ValueError("Сума повинна бути додатною")

        self._balance += amount
        self._history.append(f"Поповнення: +{amount}")

    def withdraw(self, amount):
        """Знімає гроші з рахунку."""
        if amount <= 0:
            raise ValueError("Сума повинна бути додатною")

        if amount > self._balance:
            raise ValueError("Недостатньо грошей")

        self._balance -= amount
        self._history.append(f"Зняття: -{amount}")

    def history(self):
        """Повертає копію історії операцій."""
        return self._history.copy()


if __name__ == "__main__":
    рахунок1 = BankAccount("Іван", 1000)
    рахунок2 = BankAccount("Олена", 500)

    рахунок1.deposit(200)
    рахунок1.withdraw(100)

    print(рахунок1.owner, рахунок1.balance)
    print(рахунок2.owner, рахунок2.balance)
    print(рахунок1.history())
