class Inventory:
    """Клас для роботи зі складом."""

    def __init__(self):
        """Створює порожній склад."""
        self._items = {}

    def add(self, name, qty):
        """Додає товар на склад."""
        if not name.strip() or qty <= 0:
            raise ValueError("Некоректна назва або кількість")

        if name in self._items:
            self._items[name] += qty
        else:
            self._items[name] = qty

    def remove(self, name, qty):
        """Видаляє товар зі складу."""
        if not name.strip() or qty <= 0:
            raise ValueError("Некоректна назва або кількість")

        if name not in self._items or qty > self._items[name]:
            raise ValueError("Недостатньо товару")

        self._items[name] -= qty

        if self._items[name] == 0:
            del self._items[name]

    def quantity(self, name):
        """Повертає кількість товару."""
        return self._items.get(name, 0)

    def items(self):
        """Повертає копію списку товарів."""
        return self._items.copy()


if __name__ == "__main__":
    склад = Inventory()

    склад.add("Яблука", 10)
    склад.add("Груші", 5)
    склад.add("Яблука", 3)

    склад.remove("Яблука", 4)

    print("Яблука:", склад.quantity("Яблука"))
    print("Груші:", склад.quantity("Груші"))
    print("Усі товари:", склад.items())
