class Ticket:
    """Клас для створення квитків."""

    count = 0

    def __init__(self, name):
        """Створює квиток."""
        self.name = name

        Ticket.count += 1
        self.id = Ticket.count

    @classmethod
    def created(cls):
        """Повертає кількість створених квитків."""
        return cls.count


if __name__ == "__main__":
    квиток1 = Ticket("Концерт")
    квиток2 = Ticket("Кіно")
    квиток3 = Ticket("Театр")

    print(квиток1.id, квиток1.name)
    print(квиток2.id, квиток2.name)
    print(квиток3.id, квиток3.name)

    print("Створено квитків:", Ticket.created())
