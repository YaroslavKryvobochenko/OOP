import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.2 Vehicle.py"

специфікація = importlib.util.spec_from_file_location(
    "vehicle_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Vehicle = модуль.Vehicle
Car = модуль.Car
Bike = модуль.Bike
Truck = модуль.Truck


class TestVehicle(unittest.TestCase):
    def test_car_wheels(self):
        car = Car("Toyota", 120)
        self.assertEqual(car.wheels(), 4)

    def test_bike_speed_zero(self):
        bike = Bike("Trek", 0)
        self.assertEqual(bike.speed, 0)

    def test_truck_description(self):
        truck = Truck("Volvo", 90, 15)
        self.assertIn("вантажопідйомність: 15 т", truck.describe())

    def test_inheritance(self):
        truck = Truck("Volvo", 90, 15)
        self.assertIsInstance(truck, Vehicle)

    def test_negative_speed(self):
        with self.assertRaises(ValueError):
            Car("Toyota", -10)


if __name__ == "__main__":
    unittest.main()
