from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Абстрактний клас транспортного засобу."""

    @property
    @abstractmethod
    def max_speed(self):
        """Повертає максимальну швидкість."""
        pass

    def travel_time(self, km):
        """Обчислює час подорожі в годинах."""
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")

        return km / self.max_speed


class Car(Vehicle):
    """Автомобіль."""

    @property
    def max_speed(self):
        return 180


class Bicycle(Vehicle):
    """Велосипед."""

    @property
    def max_speed(self):
        return 25


class Plane(Vehicle):
    """Літак."""

    @property
    def max_speed(self):
        return 900


if __name__ == "__main__":
    vehicles = [
        Car(),
        Bicycle(),
        Plane()
    ]

    for vehicle in vehicles:
        print(
            type(vehicle).__name__,
            vehicle.travel_time(100),
            "год."
        )
