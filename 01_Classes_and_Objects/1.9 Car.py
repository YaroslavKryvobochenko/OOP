class Car:
    """Клас для роботи з автомобілем."""

    def __init__(self, brand, tank_capacity, fuel, consumption):
        self.brand = brand
        self.tank_capacity = tank_capacity
        self.fuel = fuel
        self.consumption = consumption

    def refuel(self, liters):
        """Додає пальне в бак."""
        if liters > 0:
            self.fuel = min(
                self.fuel + liters,
                self.tank_capacity
            )

    def drive(self, km):
        """Проїжджає доступну відстань."""
        if km <= 0 or self.consumption <= 0:
            return 0

        доступна_відстань = self.range_left()
        фактична_відстань = min(km, доступна_відстань)

        витрачене_пальне = (
            фактична_відстань * self.consumption / 100
        )

        self.fuel -= витрачене_пальне

        return фактична_відстань

    def range_left(self):
        """Обчислює запас ходу."""
        if self.consumption <= 0:
            return 0

        return self.fuel / self.consumption * 100


if __name__ == "__main__":
    авто = Car("Toyota", 50, 20, 10)

    print("Запас ходу:", авто.range_left())
    print("Пройдена відстань:", авто.drive(100))

    авто.refuel(10)
    print("Пальне після заправки:", авто.fuel)
