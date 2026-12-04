class Registry:
    """Клас для зберігання створених об'єктів."""

    objects = []

    def __init__(self, name):
        """Створює об'єкт із ім'ям."""
        self.name = name
        Registry.objects.append(self)

    @classmethod
    def all(cls):
        """Повертає всі створені об'єкти."""
        return cls.objects.copy()

    @classmethod
    def find(cls, name):
        """Знаходить об'єкти за ім'ям."""
        result = []

        for obj in cls.objects:
            if obj.name == name:
                result.append(obj)

        return result

    @classmethod
    def clear(cls):
        """Очищає список об'єктів."""
        cls.objects.clear()


if __name__ == "__main__":
    Registry.clear()

    об'єкт1 = Registry("Іван")
    об'єкт2 = Registry("Олена")
    об'єкт3 = Registry("Іван")

    print("Усі об'єкти:", len(Registry.all()))
    print("Об'єкти з ім'ям Іван:", len(Registry.find("Іван")))

    Registry.clear()

    print("Після очищення:", len(Registry.all()))
