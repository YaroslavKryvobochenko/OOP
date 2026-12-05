
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.4 Adapter.py"

spec = importlib.util.spec_from_file_location("adapter", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestAdapter(unittest.TestCase):
    """Перевіряє роботу адаптерів."""

    def test_temperature_conversion(self):
        sensor = module.SensorAdapter(module.LegacySensor())
        self.assertEqual(sensor.celsius(), 25)

    def test_client(self):
        sensor = module.SensorAdapter(module.LegacySensor())
        self.assertEqual(module.show_temperature(sensor), 25)

    def test_logger_adapter(self):
        old_logger = module.OldLogger()
        logger = module.LoggerAdapter(old_logger)

        logger.log("Привіт")

        self.assertEqual(old_logger.messages, ["Привіт"])

    def test_new_sensor(self):
        class NewSensor(module.TemperatureSensor):
            def celsius(self):
                return 30

        self.assertEqual(module.show_temperature(NewSensor()), 30)


if __name__ == "__main__":
    unittest.main()
