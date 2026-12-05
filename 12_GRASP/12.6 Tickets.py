class Adult:
    """Polymorphism: дорослий квиток має повну вартість."""

    def price(self, base):
        """Повертає повну ціну квитка."""
        return base


class Child:
    """Polymorphism: дитячий квиток має половину вартості."""

    def price(self, base):
        """Повертає ціну дитячого квитка."""
        return base * 0.5


class Senior:
    """Polymorphism: квиток пенсіонера має знижку 30%."""

    def price(self, base):
        """Повертає ціну квитка."""
        return base * 0.7


class Group:
    """Polymorphism: груповий квиток сам рахує ціну зі знижкою."""

    def __init__(self, size):
        """Створює груповий квиток."""
        if size <= 0:
            raise ValueError("Кількість людей має бути більшою за нуль")

        self.size = size

    def price(self, base):
        """Повертає загальну ціну групи зі знижкою 10%."""
        return self.size * base * 0.9


def total(tickets, base):
    """Рахує суму квитків без перевірки їхніх типів."""
    if base < 0:
        raise ValueError("Базова ціна не може бути від'ємною")

    return sum(ticket.price(base) for ticket in tickets)


if __name__ == "__main__":
    tickets = [Adult(), Child(), Senior(), Group(3)]

    print(total(tickets, 100))
