class Vehicle:
    """Базовий клас транспортного засобу."""

    def __init__(self, brand, speed):
        if speed < 0:
            raise ValueError("Швидкість не може бути від'ємною")

        self.brand = brand
        self.speed = speed

    def wheels(self):
        """Повертає кількість коліс."""
        return 0

    def describe(self):
        """Повертає основну інформацію про транспорт."""
        return f"Марка: {self.brand}, швидкість: {self.speed} км/год"


class Car(Vehicle):
    """Клас легкового автомобіля."""

    def __init__(self, brand, speed):
        super().__init__(brand, speed)

    def wheels(self):
        return 4

    def describe(self):
        return f"{super().describe()}, коліс: {self.wheels()}"


class Bike(Vehicle):
    """Клас велосипеда."""

    def __init__(self, brand, speed):
        super().__init__(brand, speed)

    def wheels(self):
        return 2

    def describe(self):
        return f"{super().describe()}, коліс: {self.wheels()}"


class Truck(Vehicle):
    """Клас вантажівки."""

    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)

        if capacity < 0:
            raise ValueError("Вантажопідйомність не може бути від'ємною")

        self.capacity = capacity

    def wheels(self):
        return 6

    def describe(self):
        return (
            f"{super().describe()}, коліс: {self.wheels()}, "
            f"вантажопідйомність: {self.capacity} т"
        )


if __name__ == "__main__":
    car = Car("Toyota", 120)
    bike = Bike("Trek", 25)
    truck = Truck("Volvo", 90, 15)

    print(car.describe())
    print(bike.describe())
    print(truck.describe())
