class BankError(Exception):
    """Базовий виняток для помилок банківського рахунку."""


class InsufficientFundsError(BankError):
    """Виняток, коли на рахунку недостатньо коштів."""

    def __init__(self, balance, needed):
        self.balance = balance
        self.needed = needed

        super().__init__(
            f"Недостатньо коштів: є {balance}, потрібно {needed}"
        )


class AccountClosedError(BankError):
    """Виняток для операцій із закритим рахунком."""

    def __init__(self):
        super().__init__("Рахунок закритий")


class Account:
    """Банківський рахунок із можливістю поповнення та зняття коштів."""

    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.balance = balance
        self.closed = False

    def deposit(self, amount):
        """Поповнює рахунок."""
        if self.closed:
            raise AccountClosedError()

        if amount <= 0:
            raise ValueError("Сума має бути додатною")

        self.balance += amount

    def withdraw(self, amount):
        """Знімає кошти з рахунку."""
        if self.closed:
            raise AccountClosedError()

        if amount <= 0:
            raise ValueError("Сума має бути додатною")

        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)

        self.balance -= amount

    def close(self):
        """Закриває рахунок."""
        if self.closed:
            raise AccountClosedError()

        self.closed = True


if __name__ == "__main__":
    account = Account(1000)

    account.deposit(500)
    account.withdraw(200)

    print("Баланс:", account.balance)

    try:
        account.withdraw(2000)
    except BankError as error:
        print("Помилка банку:", error)

    account.close()
