import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.1 Car.py"

специфікація = importlib.util.spec_from_file_location(
    "car_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Car = модуль.Car


class TestCar(unittest.TestCase):

    def test_start_and_stop(self):
        car = Car(150)

        car.start()
        self.assertTrue(car.is_running)

        car.stop()
        self.assertFalse(car.is_running)

    def test_drive(self):
        car = Car(150)
        car.start()
        car.drive(20)

        self.assertEqual(car.mileage, 20)

    def test_drive_without_engine(self):
        car = Car(150)

        with self.assertRaises(RuntimeError):
            car.drive(10)

    def test_invalid_distance(self):
        car = Car(150)
        car.start()

        with self.assertRaises(ValueError):
            car.drive(0)

    def test_invalid_power(self):
        with self.assertRaises(ValueError):
            Car(0)


if __name__ == "__main__":
    unittest.main()
