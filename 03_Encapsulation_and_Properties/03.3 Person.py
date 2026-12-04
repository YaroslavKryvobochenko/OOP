class Person:
    """Клас для зберігання інформації про людину."""

    def __init__(self, name, age):
        """Створює людину."""
        self.name = name
        self.age = age

    @property
    def name(self):
        """Повертає ім'я."""
        return self._name

    @name.setter
    def name(self, value):
        """Перевіряє та встановлює ім'я."""
        value = value.strip()

        if not value:
            raise ValueError("Ім'я не може бути порожнім")

        self._name = value

    @property
    def age(self):
        """Повертає вік."""
        return self._age

    @age.setter
    def age(self, value):
        """Перевіряє та встановлює вік."""
        if not isinstance(value, int) or not 0 <= value <= 150:
            raise ValueError("Вік повинен бути від 0 до 150")

        self._age = value

    @property
    def is_adult(self):
        """Перевіряє, чи є людина повнолітньою."""
        return self._age >= 18


if __name__ == "__main__":
    людина1 = Person(" Іван ", 20)
    людина2 = Person("Олена", 16)

    print(людина1.name, людина1.age, людина1.is_adult)
    print(людина2.name, людина2.age, людина2.is_adult)
