from abc import ABC, abstractmethod


class RateProvider(ABC):
    """Protected Variations: приховує спосіб отримання курсів."""

    @abstractmethod
    def rate(self, source, target):
        """Повертає курс обміну."""
        pass


class FixedRates(RateProvider):
    """Protected Variations: надає фіксовані курси."""

    def __init__(self, rates):
        """Створює набір курсів."""
        self.__rates = rates

    def rate(self, source, target):
        """Повертає курс для двох валют."""
        if source == target:
            return 1

        try:
            return self.__rates[(source, target)]
        except KeyError:
            raise ValueError("Курс не знайдено")


class CachedRates(RateProvider):
    """Protected Variations: додає кешування до іншого провайдера."""

    def __init__(self, provider):
        """Отримує джерело курсів."""
        self.__provider = provider
        self.__cache = {}
        self.calls = 0

    def rate(self, source, target):
        """Повертає курс із кешу або звертається до джерела."""
        key = (source, target)

        if key not in self.__cache:
            self.calls += 1
            self.__cache[key] = self.__provider.rate(
                source, target
            )

        return self.__cache[key]


class Money:
    """Information Expert: зберігає суму та валюту власних грошей."""

    def __init__(self, amount, currency):
        """Створює грошову суму."""
        if amount < 0:
            raise ValueError("Сума не може бути від'ємною")

        self.amount = amount
        self.currency = currency

    def convert(self, to, provider):
        """Конвертує суму через переданий провайдер курсів."""
        exchange_rate = provider.rate(self.currency, to)

        return Money(
            self.amount * exchange_rate,
            to
        )

    def __repr__(self):
        """Повертає текстове представлення грошей."""
        return f"{self.amount} {self.currency}"


if __name__ == "__main__":
    rates = FixedRates({
        ("UAH", "USD"): 0.025,
        ("USD", "UAH"): 40
    })

    cached = CachedRates(rates)

    money = Money(4000, "UAH")
    print(money.convert("USD", cached))
    print("Звернень до джерела:", cached.calls)
