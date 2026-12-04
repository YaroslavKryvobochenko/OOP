def largest(items, key=None):
    """Повертає найбільший елемент послідовності."""
    if not items:
        return None

    if key is None:
        return max(items)

    return max(items, key=key)


class Product:
    """Клас товару з ціною для порівняння."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __lt__(self, other):
        return self.price < other.price


class TypedList:
    """Список, який приймає елементи тільки заданого типу."""

    def __init__(self, item_type):
        self.item_type = item_type
        self.items = []

    def add(self, item):
        """Додає елемент, якщо він має потрібний тип."""
        if not isinstance(item, self.item_type):
            raise TypeError("Неправильний тип елемента")

        self.items.append(item)

    def __len__(self):
        """Повертає кількість елементів."""
        return len(self.items)

    def __getitem__(self, index):
        """Повертає елемент за індексом."""
        return self.items[index]


if __name__ == "__main__":
    numbers = [3, 8, 2, 10]
    words = ["яблуко", "банан", "груша"]

    products = [
        Product("Телефон", 15000),
        Product("Ноутбук", 30000),
        Product("Миша", 800)
    ]

    print("Найбільше число:", largest(numbers))
    print("Найбільше слово:", largest(words))
    print("Найдорожчий товар:", largest(products).name)

    names = TypedList(str)
    names.add("Іван")
    names.add("Олена")

    print("Імена:", names.items)
