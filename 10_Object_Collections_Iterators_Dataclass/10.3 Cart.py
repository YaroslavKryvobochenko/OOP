from dataclasses import dataclass, field


@dataclass
class Cart:
    """Кошик із товарами та їхніми цінами."""
    items: list = field(default_factory=list)

    def add(self, name, price, qty):
        """Додає товар до кошика."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва товару не може бути порожньою")

        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")

        self.items.append({
            "name": name,
            "price": price,
            "qty": qty
        })

    def total(self):
        """Обчислює загальну вартість товарів."""
        return sum(
            item["price"] * item["qty"]
            for item in self.items
        )


if __name__ == "__main__":
    first = Cart()
    second = Cart()

    first.add("Хліб", 30, 2)
    first.add("Молоко", 45, 1)

    print("Перший кошик:", first.items)
    print("Сума:", first.total())

    print("Другий кошик:", second.items)
