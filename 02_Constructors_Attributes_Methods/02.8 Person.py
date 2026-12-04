class Person:
    """Клас для зберігання інформації про людину."""

    def __init__(self, first_name, last_name):
        """Створює людину."""
        self.first_name = first_name
        self.last_name = last_name

    @classmethod
    def from_full_name(cls, full_name):
        """Створює людину з повного імені."""
        parts = full_name.split()

        if len(parts) != 2:
            raise ValueError("Потрібно вказати ім'я та прізвище")

        return cls(parts[0], parts[1])

    def full_name(self):
        """Повертає повне ім'я."""
        return self.first_name + " " + self.last_name

    def initials(self):
        """Повертає ініціали."""
        return self.first_name[0].upper() + "." + self.last_name[0].upper() + "."


if __name__ == "__main__":
    людина1 = Person("Іван", "Коваль")
    людина2 = Person.from_full_name("Олена Петренко")
    людина3 = Person.from_full_name("Петро Іваненко")

    print(людина1.full_name(), людина1.initials())
    print(людина2.full_name(), людина2.initials())
    print(людина3.full_name(), людина3.initials())
