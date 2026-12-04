class LightSwitch:
    """Клас вимикача світла."""

    def __init__(self):
        self.on = False
        self.switch_count = 0

    def toggle(self):
        """Змінює стан світла."""
        self.on = not self.on
        self.switch_count += 1

    def is_on(self):
        """Повертає стан світла."""
        return self.on

    def switches(self):
        """Повертає кількість перемикань."""
        return self.switch_count


if __name__ == "__main__":
    вимикач = LightSwitch()

    вимикач.toggle()
    print("Світло увімкнене:", вимикач.is_on())

    вимикач.toggle()
    print("Світло увімкнене:", вимикач.is_on())

    print("Кількість перемикань:", вимикач.switches())
