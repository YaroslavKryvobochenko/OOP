
from abc import ABC, abstractmethod


class TemperatureSensor(ABC):
    """Спільний інтерфейс датчика."""

    @abstractmethod
    def celsius(self):
        pass


class Logger(ABC):
    """Спільний інтерфейс журналу."""

    @abstractmethod
    def log(self, message):
        pass


class LegacySensor:
    """Старий датчик повертає температуру у Фаренгейтах."""

    def read_fahrenheit(self):
        return 77


class OldLogger:
    """Старий журнал використовує метод write_line."""

    def __init__(self):
        self.messages = []

    def write_line(self, message):
        self.messages.append(message)


class SensorAdapter(TemperatureSensor):
    """Перетворює старий датчик на новий інтерфейс."""

    def __init__(self, sensor):
        self.sensor = sensor

    def celsius(self):
        fahrenheit = self.sensor.read_fahrenheit()
        return (fahrenheit - 32) * 5 / 9


class LoggerAdapter(Logger):
    """Перетворює старий журнал на новий інтерфейс."""

    def __init__(self, logger):
        self.logger = logger

    def log(self, message):
        self.logger.write_line(message)


def show_temperature(sensor: TemperatureSensor):
    """Виводить температуру через спільний інтерфейс."""
    return sensor.celsius()


# Приклад роботи
old_sensor = LegacySensor()
sensor = SensorAdapter(old_sensor)

old_logger = OldLogger()
logger = LoggerAdapter(old_logger)

temperature = show_temperature(sensor)
logger.log("Температура: " + str(temperature))

print("Температура:", temperature)
print("Повідомлення журналу:", old_logger.messages)
