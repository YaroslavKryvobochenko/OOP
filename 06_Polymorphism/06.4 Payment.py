class Card:
    """Оплата банківською карткою з комісією 1.5%."""

    def pay(self, amount):
        """Повертає суму списання та комісію."""
        if amount <= 0:
            raise ValueError("Сума має бути більшою за нуль")

        fee = amount * 0.015
        return amount + fee, fee


class PayPal:
    """Оплата через PayPal з комісією 3% і 5 гривень."""

    def pay(self, amount):
        """Повертає суму списання та комісію."""
        if amount <= 0:
            raise ValueError("Сума має бути більшою за нуль")

        fee = amount * 0.03 + 5
        return amount + fee, fee


class Crypto:
    """Оплата криптовалютою з комісією 0.5%."""

    def pay(self, amount):
        """Повертає суму списання та комісію."""
        if amount <= 0:
            raise ValueError("Сума має бути більшою за нуль")

        fee = amount * 0.005
        return amount + fee, fee


def cheapest(methods, amount):
    """Повертає платіжний метод із найменшою комісією."""
    if not methods:
        return None

    best_method = methods[0]
    best_fee = best_method.pay(amount)[1]

    for method in methods[1:]:
        fee = method.pay(amount)[1]

        if fee < best_fee:
            best_method = method
            best_fee = fee

    return best_method


if __name__ == "__main__":
    methods = [Card(), PayPal(), Crypto()]

    for method in methods:
        total, fee = method.pay(1000)
        print(method.__class__.__name__, total, fee)

    print("Найдешевший:", cheapest(methods, 1000).__class__.__name__)
