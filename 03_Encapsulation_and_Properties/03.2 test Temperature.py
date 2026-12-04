import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.2 Temperature.py"

специфікація = importlib.util.spec_from_file_location(
    "temperature", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Temperature = модуль.Temperature


class TestTemperature(unittest.TestCase):

    def test_celsius(self):
        температура = Temperature(25)

        self.assertEqual(температура.celsius, 25)

    def test_fahrenheit(self):
        температура = Temperature(0)

        self.assertEqual(температура.fahrenheit, 32)

    def test_set_fahrenheit(self):
        температура = Temperature(0)
        температура.fahrenheit = 212

        self.assertAlmostEqual(температура.celsius, 100)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            Temperature(-300)

    def test_invalid_setter(self):
        температура = Temperature(20)

        with self.assertRaises(ValueError):
            температура.celsius = -300


if __name__ == "__main__":
    unittest.main()
