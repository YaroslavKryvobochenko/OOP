class Account:
    """Базовий клас банківського рахунку."""

    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.balance = balance

    def withdraw(self, amount):
        """Знімає гроші з рахунку."""
        if amount <= 0:
            raise ValueError("Сума має бути більшою за нуль")

        if amount > self.balance:
            raise ValueError("Недостатньо коштів")

        self.balance -= amount
        return self.balance


class SavingsAccount(Account):
    """Накопичувальний рахунок із відсотками."""

    def __init__(self, balance, interest_rate):
        super().__init__(balance)

        if interest_rate < 0:
            raise ValueError("Відсоток не може бути від'ємним")

        self.interest_rate = interest_rate

    def add_interest(self):
        """Додає відсотки до балансу."""
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        return self.balance


class CheckingAccount(Account):
    """Рахунок із можливістю овердрафту."""

    def __init__(self, balance, overdraft_limit):
        super().__init__(balance)

        if overdraft_limit < 0:
            raise ValueError("Ліміт не може бути від'ємним")

        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сума має бути більшою за нуль")

        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Перевищено ліміт овердрафту")

        if amount <= self.balance:
            return super().withdraw(amount)

        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    account = Account(1000)
    savings = SavingsAccount(2000, 5)
    checking = CheckingAccount(500, 300)

    account.withdraw(200)
    savings.add_interest()
    checking.withdraw(700)

    print("Звичайний рахунок:", account.balance)
    print("Накопичувальний рахунок:", savings.balance)
    print("Рахунок з овердрафтом:", checking.balance)
