from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Колекція товарів із кількістю за артикулом SKU."""

    def __init__(self, data=None):
        """Створює склад і додає початкові дані."""
        self.__data = {}

        if data is not None:
            self.update(data)

    def __getitem__(self, sku):
        """Повертає кількість товару."""
        return self.__data[sku]

    def __setitem__(self, sku, quantity):
        """Записує кількість товару з перевіркою."""
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError("SKU не може бути порожнім")

        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or quantity < 0
        ):
            raise ValueError("Кількість має бути невід'ємним цілим числом")

        self.__data[sku] = quantity

    def __delitem__(self, sku):
        """Видаляє товар за артикулом."""
        del self.__data[sku]

    def __iter__(self):
        """Повертає ітератор артикулів."""
        return iter(self.__data)

    def __len__(self):
        """Повертає кількість різних товарів."""
        return len(self.__data)

    def total(self):
        """Повертає загальну кількість усіх товарів."""
        return sum(self.__data.values())

    def __repr__(self):
        """Повертає текстове представлення складу."""
        return f"Inventory({self.__data!r})"


if __name__ == "__main__":
    inventory = Inventory()

    inventory["A101"] = 10
    inventory["B202"] = 5

    print("Склад:", inventory)
    print("Усього товарів:", inventory.total())

    print("Кількість A101:", inventory.get("A101"))

    inventory.update({"C303": 7})

    print("Позиції:", list(inventory.items()))

    inventory.pop("B202")

    print("Після видалення:", inventory)
