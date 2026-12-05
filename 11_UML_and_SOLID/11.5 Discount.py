class Discount:
    """Базова стратегія знижки."""

    def apply(self, amount):
        return amount


class RegularDiscount(Discount):
    """Знижка звичайного клієнта."""

    def apply(self, amount):
        return amount * 0.95


class VipDiscount(Discount):
    """Знижка VIP-клієнта."""

    def apply(self, amount):
        return amount * 0.80


class StudentDiscount(Discount):
    """Знижка студента."""

    def apply(self, amount):
        return amount * 0.90


def price(amount, discount):
    """Обчислює ціну за переданою стратегією."""
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")

    return discount.apply(amount)


# Нова стратегія. Старі класи не змінюємо.
class EmployeeDiscount(Discount):
    """Знижка працівника."""

    def apply(self, amount):
        return amount * 0.70


if __name__ == "__main__":
    print(price(1000, RegularDiscount()))
    print(price(1000, VipDiscount()))
    print(price(1000, EmployeeDiscount()))
