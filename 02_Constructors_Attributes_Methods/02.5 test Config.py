import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.5 Config.py"
специфікація = importlib.util.spec_from_file_location("config", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Config = модуль.Config


class TestConfig(unittest.TestCase):

    def test_default_value(self):
        config = Config()
        self.assertEqual(config.get("language"), "uk")

    def test_custom_value(self):
        config = Config({"theme": "dark"})
        self.assertEqual(config.get("theme"), "dark")

    def test_unknown_value(self):
        config = Config()
        self.assertIsNone(config.get("unknown"))

    def test_objects_are_independent(self):
        config1 = Config()
        config2 = Config()

        config1.settings["volume"] = 90

        self.assertEqual(config1.get("volume"), 90)
        self.assertEqual(config2.get("volume"), 50)


if __name__ == "__main__":
    unittest.main()
