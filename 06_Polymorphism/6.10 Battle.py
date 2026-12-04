class Character:
    """Базовий клас ігрового персонажа."""

    def __init__(self, name, damage):
        if damage < 0:
            raise ValueError("Шкода не може бути від'ємною")

        self.name = name
        self.damage = damage

    def attack(self):
        """Повертає шкоду персонажа."""
        return self.damage


class Warrior(Character):
    """Клас воїна."""

    def __init__(self, name, damage):
        super().__init__(name, damage)


class Mage(Character):
    """Клас мага, який використовує ману."""

    def __init__(self, name, damage, mana):
        super().__init__(name, damage)
        self.mana = mana

    def attack(self):
        if self.mana > 0:
            self.mana -= 1
            return super().attack()

        return 1


class Archer(Character):
    """Клас лучника з випадковою перевіркою влучання."""

    def __init__(self, name, damage, dice):
        super().__init__(name, damage)
        self.dice = dice

    def attack(self):
        if self.dice() == 1:
            return 0

        return super().attack()


def battle(team, hp):
    """Рахує кількість раундів для перемоги над ворогом."""
    if hp <= 0:
        return 0

    if not team:
        raise ValueError("Команда не може бути порожньою")

    for character in team:
        if not callable(character.attack):
            raise TypeError("Усі учасники повинні мати метод attack()")

    rounds = 0

    while hp > 0:
        rounds += 1

        for character in team:
            hp -= character.attack()

            if hp <= 0:
                return rounds


if __name__ == "__main__":
    warrior = Warrior("Воїн", 10)
    mage = Mage("Маг", 20, 2)
    archer = Archer("Лучник", 15, lambda: 6)

    team = [warrior, mage, archer]

    print("Шкода воїна:", warrior.attack())
    print("Шкода мага:", mage.attack())
    print("Шкода лучника:", archer.attack())

    print("Раундів до перемоги:", battle(team, 100))
