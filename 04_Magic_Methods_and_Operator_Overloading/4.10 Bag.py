class Bag:
    """Мультимножина елементів."""

    def __init__(self, items=None):
        if items is None:
            items = {}

        if not isinstance(items, dict):
            raise ValueError("Потрібно передати словник")

        self.items = {}

        for name, quantity in items.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Назва елемента не може бути порожньою")

            if not isinstance(quantity, int) or isinstance(quantity, bool):
                raise ValueError("Кількість має бути цілим числом")

            if quantity < 0:
                raise ValueError("Кількість не може бути від'ємною")

            if quantity > 0:
                self.items[name] = quantity

    def __str__(self):
        return str(self.items)

    def __repr__(self):
        return f"Bag({self.items!r})"

    def __getitem__(self, name):
        return self.items.get(name, 0)

    def __setitem__(self, name, quantity):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва елемента не може бути порожньою")

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise ValueError("Кількість має бути цілим числом")

        if quantity < 0:
            raise ValueError("Кількість не може бути від'ємною")

        if quantity == 0:
            self.items.pop(name, None)
        else:
            self.items[name] = quantity

    def __len__(self):
        return sum(self.items.values())

    def __contains__(self, name):
        return name in self.items

    def __iter__(self):
        for name, quantity in self.items.items():
            for i in range(quantity):
                yield name

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        result = self.items.copy()

        for name, quantity in other.items.items():
            result[name] = result.get(name, 0) + quantity

        return Bag(result)

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        return self.items == other.items


if __name__ == "__main__":
    a = Bag({"apple": 2, "banana": 1})
    b = Bag({"apple": 1, "orange": 2})

    print("Перший набір:", a)
    print("Другий набір:", b)
    print("Об'єднання:", a + b)

    print("Кількість яблук:", a["apple"])
    print("Усього елементів:", len(a))

    print("Елементи:")

    for item in a:
        print(item)
