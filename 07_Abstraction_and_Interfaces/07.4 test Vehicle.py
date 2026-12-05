import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.4 Vehicle.py"

специфікація = importlib.util.spec_from_file_location(
    "vehicle_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Vehicle = модуль.Vehicle
Car = модуль.Car
Bicycle = модуль.Bicycle
Plane = модуль.Plane


class TestVehicle(unittest.TestCase):

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Vehicle()

    def test_max_speed(self):
        self.assertEqual(Car().max_speed, 180)
        self.assertEqual(Bicycle().max_speed, 25)
        self.assertEqual(Plane().max_speed, 900)

    def test_travel_time(self):
        self.assertAlmostEqual(Car().travel_time(360), 2)
        self.assertAlmostEqual(Bicycle().travel_time(50), 2)

    def test_zero_distance(self):
        self.assertEqual(Plane().travel_time(0), 0)

    def test_negative_distance(self):
        with self.assertRaises(ValueError):
            Car().travel_time(-10)


if __name__ == "__main__":
    unittest.main()
