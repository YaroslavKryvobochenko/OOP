import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.3 Config.py"

специфікація = importlib.util.spec_from_file_location(
    "config_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

ConfigError = модуль.ConfigError
load_port = модуль.load_port


class TestConfig(unittest.TestCase):

    def test_valid_port(self):
        self.assertEqual(load_port({"port": "8080"}), 8080)

    def test_missing_port(self):
        with self.assertRaises(ConfigError) as error:
            load_port({})

        self.assertIsInstance(error.exception.__cause__, KeyError)

    def test_invalid_port_value(self):
        with self.assertRaises(ConfigError) as error:
            load_port({"port": "abc"})

        self.assertIsInstance(error.exception.__cause__, ValueError)

    def test_port_out_of_range(self):
        with self.assertRaises(ConfigError):
            load_port({"port": "70000"})

    def test_boundary_ports(self):
        self.assertEqual(load_port({"port": "1"}), 1)
        self.assertEqual(load_port({"port": "65535"}), 65535)


if __name__ == "__main__":
    unittest.main()
