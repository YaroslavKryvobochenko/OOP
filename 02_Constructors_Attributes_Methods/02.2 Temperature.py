class Temperature:
    """Клас для роботи з температурою."""

    def __init__(self, celsius):
        """Створює температуру в градусах Цельсія."""
        if not self.is_valid(celsius):
            raise ValueError("Некоректна температура")

        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        """Створює температуру з Фаренгейтів."""
        celsius = (fahrenheit - 32) * 5 / 9
        return cls(celsius)

    @classmethod
    def from_kelvin(cls, kelvin):
        """Створює температуру з Кельвінів."""
        if kelvin < 0:
            raise ValueError("Кельвіни не можуть бути від'ємними")

        celsius = kelvin - 273.15
        return cls(celsius)

    def to_fahrenheit(self):
        """Переводить температуру у Фаренгейти."""
        return self.celsius * 9 / 5 + 32

    @staticmethod
    def is_valid(celsius):
        """Перевіряє допустимість температури."""
        return celsius >= -273.15


if __name__ == "__main__":
    температура1 = Temperature(25)
    температура2 = Temperature.from_fahrenheit(68)
    температура3 = Temperature.from_kelvin(300)

    print(температура1.celsius)
    print(температура2.celsius)
    print(температура3.celsius)
    print("У Фаренгейтах:", температура1.to_fahrenheit())
