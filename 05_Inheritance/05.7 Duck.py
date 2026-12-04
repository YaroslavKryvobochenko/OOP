class Walker:
    """Міксин для пересування пішки."""

    def move(self):
        return ["ходить"]


class Swimmer:
    """Міксин для плавання."""

    def move(self):
        ways = super().move()
        ways.append("плаває")
        return ways


class Flyer:
    """Міксин для польоту."""

    def move(self):
        ways = super().move()
        ways.append("літає")
        return ways


class Duck(Flyer, Swimmer, Walker):
    """Клас качки з кількома способами пересування."""

    def move(self):
        return super().move()


if __name__ == "__main__":
    duck = Duck()

    print("Способи пересування:", duck.move())
    print("Порядок MRO:")

    for class_name in Duck.mro():
        print(class_name.__name__)
