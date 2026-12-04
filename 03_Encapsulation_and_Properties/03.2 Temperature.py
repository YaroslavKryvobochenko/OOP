class Temperature:
    """Клас для роботи з температурою."""

    def __init__(self, celsius):
        """Створює температуру."""
        self.celsius = celsius

    @property
    def celsius(self):
        """Повертає температуру в Цельсіях."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Перевіряє та встановлює температуру."""
        if value < -273.15:
            raise ValueError("Температура нижче абсолютного нуля")

        self._celsius = value

    @property
    def fahrenheit(self):
        """Повертає температуру у Фаренгейтах."""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Встановлює температуру у Фаренгейтах."""
        celsius = (value - 32) * 5 / 9
        self.celsius = celsius


if __name__ == "__main__":
    температура1 = Temperature(25)
    температура2 = Temperature(0)

    температура1.fahrenheit = 100

    print("Цельсії:", температура1.celsius)
    print("Фаренгейти:", температура1.fahrenheit)
    print("Друга температура:", температура2.celsius)
