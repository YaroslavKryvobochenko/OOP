class Item:
    """Базовий клас ігрового предмета."""

    def __init__(self, name, weight):
        if not name:
            raise ValueError("Назва не може бути порожньою")

        if weight < 0:
            raise ValueError("Вага не може бути від'ємною")

        self.name = name
        self.weight = weight


class Weapon(Item):
    """Клас зброї."""

    def __init__(self, name, weight, damage):
        super().__init__(name, weight)

        if damage < 0:
            raise ValueError("Шкода не може бути від'ємною")

        self.damage = damage


class Potion(Item):
    """Клас зілля."""

    def __init__(self, name, weight, healing):
        super().__init__(name, weight)

        if healing < 0:
            raise ValueError("Лікування не може бути від'ємним")

        self.healing = healing


class Armor(Item):
    """Клас обладунків."""

    def __init__(self, name, weight, defense):
        super().__init__(name, weight)

        if defense < 0:
            raise ValueError("Захист не може бути від'ємним")

        self.defense = defense


class Inventory:
    """Інвентар для зберігання предметів."""

    def __init__(self):
        self.items = []

    def add(self, item):
        """Додає предмет до інвентарю."""
        if not isinstance(item, Item):
            raise TypeError("Можна додавати тільки предмети Item")

        self.items.append(item)

    def total_weight(self):
        """Повертає загальну вагу предметів."""
        total = 0

        for item in self.items:
            total += item.weight

        return total

    def of_type(self, cls):
        """Повертає предмети вказаного типу."""
        result = []

        for item in self.items:
            if isinstance(item, cls):
                result.append(item)

        return result

    def strongest_weapon(self):
        """Повертає зброю з найбільшою шкодою."""
        weapons = self.of_type(Weapon)

        if not weapons:
            return None

        strongest = weapons[0]

        for weapon in weapons:
            if weapon.damage > strongest.damage:
                strongest = weapon

        return strongest


if __name__ == "__main__":
    inventory = Inventory()

    sword = Weapon("Меч", 5, 50)
    potion = Potion("Зілля здоров'я", 1, 30)
    armor = Armor("Щит", 8, 40)
    axe = Weapon("Сокира", 6, 70)

    inventory.add(sword)
    inventory.add(potion)
    inventory.add(armor)
    inventory.add(axe)

    print("Загальна вага:", inventory.total_weight())
    print("Зброя:", [item.name for item in inventory.of_type(Weapon)])
    print("Найсильніша зброя:", inventory.strongest_weapon().name)
