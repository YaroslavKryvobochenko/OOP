class Engine:
    """Двигун автомобіля. Частина композиції Car."""

    def __init__(self, power):
        if power <= 0:
            raise ValueError("Потужність має бути додатною")

        self.power = power
        self._running = False

    @property
    def is_running(self):
        return self._running

    def start(self):
        self._running = True

    def stop(self):
        self._running = False


class Car:
    """Автомобіль. Композиція: створює та містить власний Engine."""

    def __init__(self, engine_power):
        self.__engine = Engine(engine_power)
        self.__mileage = 0

    @property
    def mileage(self):
        return self.__mileage

    @property
    def is_running(self):
        return self.__engine.is_running

    def start(self):
        self.__engine.start()

    def stop(self):
        self.__engine.stop()

    def drive(self, km):
        if not self.__engine.is_running:
            raise RuntimeError("Спочатку потрібно запустити двигун")

        if km <= 0:
            raise ValueError("Відстань має бути додатною")

        self.__mileage += km


if __name__ == "__main__":
    car = Car(150)

    car.start()
    car.drive(25)
    car.drive(10)

    print("Двигун запущений:", car.is_running)
    print("Пробіг:", car.mileage, "км")

    car.stop()
