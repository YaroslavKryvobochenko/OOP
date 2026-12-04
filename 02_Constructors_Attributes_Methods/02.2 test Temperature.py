import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.2 Temperature.py"
специфікація = importlib.util.spec_from_file_location("temperature", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Temperature = модуль.Temperature


class TestTemperature(unittest.TestCase):

    def test_from_fahrenheit(self):
        температура = Temperature.from_fahrenheit(68)
        self.assertAlmostEqual(температура.celsius, 20)

    def test_from_kelvin(self):
        температура = Temperature.from_kelvin(273.15)
        self.assertAlmostEqual(температура.celsius, 0)

    def test_to_fahrenheit(self):
        температура = Temperature(0)
        self.assertAlmostEqual(температура.to_fahrenheit(), 32)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            Temperature(-300)


if __name__ == "__main__":
    unittest.main()
