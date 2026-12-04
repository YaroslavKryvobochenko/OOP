import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.6 Thermostat.py"

специфікація = importlib.util.spec_from_file_location(
    "thermostat", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Thermostat = модуль.Thermostat


class TestThermostat(unittest.TestCase):

    def test_normal_temperature(self):
        термостат = Thermostat(10, 30, 22)

        self.assertEqual(термостат.target, 22)

    def test_limit_maximum(self):
        термостат = Thermostat(10, 30, 40)

        self.assertEqual(термостат.target, 30)

    def test_limit_minimum(self):
        термостат = Thermostat(10, 30, 5)

        self.assertEqual(термостат.target, 10)

    def test_heating_needed(self):
        термостат = Thermostat(10, 30, 22)

        self.assertTrue(термостат.heating_needed(18))
        self.assertFalse(термостат.heating_needed(25))

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            Thermostat(30, 10, 20)


if __name__ == "__main__":
    unittest.main()
