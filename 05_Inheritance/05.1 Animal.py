class Animal:
    """Базовий клас для тварин."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        """Повертає звук тварини."""
        return "Невідомий звук"

    def intro(self):
        """Представляє тварину та її звук."""
        return f"Я {self.name}. {self.speak()}"


class Dog(Animal):
    """Клас собаки."""

    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Гав!"


class Cat(Animal):
    """Клас кота."""

    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Няв!"


class Cow(Animal):
    """Клас корови."""

    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Му!"


if __name__ == "__main__":
    dog = Dog("Бобік")
    cat = Cat("Мурчик")
    cow = Cow("Зірка")

    print(dog.intro())
    print(cat.intro())
    print(cow.intro())
