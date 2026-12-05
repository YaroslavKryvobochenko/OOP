from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Money:
    """Незмінна грошова сума з валютою."""
    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        """Перевіряє суму та назву валюти."""
        if isinstance(self.amount, bool):
            raise ValueError("Некоректна сума")

        if not isinstance(self.amount, (int, float)):
            raise ValueError("Сума має бути числом")

        if not isfinite(self.amount):
            raise ValueError("Сума має бути скінченною")

        if not isinstance(self.currency, str) or not self.currency.strip():
            raise ValueError("Валюта не може бути порожньою")

    def add(self, other):
        """Додає суму в тій самій валюті."""
        if not isinstance(other, Money):
            raise TypeError("Можна додавати лише Money")

        if self.currency != other.currency:
            raise ValueError("Валюти мають збігатися")

        return Money(self.amount + other.amount, self.currency)


if __name__ == "__main__":
    first = Money(100)
    second = Money(50)

    print("Сума:", first.add(second))

    money_set = {first, second}
    money_dict = {first: "Готівка"}

    print("Множина:", money_set)
    print("Словник:", money_dict)

    try:
        first.amount = 200
    except AttributeError as error:
        print("Змінювати поле не можна:", error)
