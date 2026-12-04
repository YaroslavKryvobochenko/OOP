class Thermostat:
    """Клас для керування температурою."""

    def __init__(self, min_t, max_t, target):
        """Створює термостат."""
        if min_t > max_t:
            raise ValueError("Мінімальна температура більша за максимальну")

        self._min_t = min_t
        self._max_t = max_t
        self.target = target

    @property
    def target(self):
        """Повертає цільову температуру."""
        return self._target

    @target.setter
    def target(self, value):
        """Обмежує температуру заданим діапазоном."""
        if value < self._min_t:
            value = self._min_t

        if value > self._max_t:
            value = self._max_t

        self._target = value

    def heating_needed(self, current):
        """Перевіряє, чи потрібно нагрівати приміщення."""
        return current < self._target


if __name__ == "__main__":
    термостат1 = Thermostat(10, 30, 22)
    термостат2 = Thermostat(15, 25, 28)

    print("Температура першого:", термостат1.target)
    print("Температура другого:", термостат2.target)

    print("Потрібне нагрівання:", термостат1.heating_needed(18))

    термостат1.target = 5
    print("Нова температура:", термостат1.target)
