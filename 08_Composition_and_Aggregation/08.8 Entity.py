class Health:
    """Компонент здоров'я. Частина композиції Entity."""

    def __init__(self, value):
        if value <= 0:
            raise ValueError("Здоров'я має бути додатним")

        self.__value = value

    @property
    def value(self):
        return self.__value

    def damage(self, amount):
        if amount < 0:
            raise ValueError("Шкода не може бути від'ємною")

        self.__value = max(0, self.__value - amount)


class Mover:
    """Компонент руху. Частина композиції Entity."""

    def __init__(self, speed):
        if speed <= 0:
            raise ValueError("Швидкість має бути додатною")

        self.__speed = speed

    @property
    def speed(self):
        return self.__speed


class Attacker:
    """Компонент атаки. Частина композиції Entity."""

    def __init__(self, damage):
        if damage <= 0:
            raise ValueError("Сила атаки має бути додатною")

        self.__damage = damage

    @property
    def damage(self):
        return self.__damage


class Entity:
    """Ігрова сутність. Композиція: володіє власними компонентами."""

    def __init__(self):
        self.__components = {}

    def add_component(self, component):
        self.__components[type(component)] = component

    def has_component(self, component_type):
        return component_type in self.__components

    def _get_component(self, component_type):
        return self.__components.get(component_type)


class Orc(Entity):
    """Орк. Композиція: має здоров'я, рух і атаку."""

    def __init__(self):
        super().__init__()
        self.add_component(Health(100))
        self.add_component(Mover(5))
        self.add_component(Attacker(20))


class Tower(Entity):
    """Вежа. Композиція: має здоров'я та атаку."""

    def __init__(self):
        super().__init__()
        self.add_component(Health(200))
        self.add_component(Attacker(30))


class Rock(Entity):
    """Камінь. Композиція: має лише здоров'я."""

    def __init__(self):
        super().__init__()
        self.add_component(Health(50))


def attack(a, b):
    """Атакує сутність, якщо вона має Attacker, а ціль — Health."""
    if not a.has_component(Attacker):
        raise TypeError("У нападника немає компонента Attacker")

    if not b.has_component(Health):
        raise TypeError("У цілі немає компонента Health")

    attacker = a._get_component(Attacker)
    health = b._get_component(Health)

    health.damage(attacker.damage)


if __name__ == "__main__":
    orc = Orc()
    tower = Tower()
    rock = Rock()

    attack(orc, tower)
    attack(tower, rock)

    print("Здоров'я вежі:", tower._get_component(Health).value)
    print("Здоров'я каменя:", rock._get_component(Health).value)
