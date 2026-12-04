class Pizza:
    """Клас для створення піци."""

    def __init__(self, size=30, toppings=None):
        """Створює піцу."""
        self.size = size

        if toppings is None:
            self.toppings = []
        else:
            self.toppings = toppings.copy()

    def add(self, topping):
        """Додає добавку до піци."""
        self.toppings.append(topping)
        return self

    def price(self):
        """Рахує вартість піци."""
        return self.size * 5 + len(self.toppings) * 10


if __name__ == "__main__":
    піца1 = Pizza()
    піца2 = Pizza(40)
    піца3 = Pizza(25)

    піца1.add("Сир").add("Гриби")
    піца2.add("Ковбаса")

    print("Піца 1:", піца1.toppings, піца1.price(), "грн")
    print("Піца 2:", піца2.toppings, піца2.price(), "грн")
    print("Піца 3:", піца3.toppings, піца3.price(), "грн")
