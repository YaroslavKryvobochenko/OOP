
import importlib.util
from pathlib import Path
import unittest


# Завантажуємо клас AppConfig
path = Path(__file__).parent / "13.1 AppConfig.py"

spec = importlib.util.spec_from_file_location(
    "app_config", path
)

module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

AppConfig = module.AppConfig


class TestAppConfig(unittest.TestCase):
    """Тести для патерну Singleton."""

    def setUp(self):
        self.config = AppConfig()
        self.config.reset()

    def test_single_instance(self):
        """Перевіряємо, що об'єкт один."""
        config2 = AppConfig()
        self.assertIs(self.config, config2)

    def test_set_and_get(self):
        """Перевіряємо збереження налаштувань."""
        self.config.set("theme", "dark")
        self.assertEqual(self.config.get("theme"), "dark")

    def test_default_value(self):
        """Перевіряємо значення за замовчуванням."""
        self.assertEqual(
            self.config.get("language", "uk"),
            "uk"
        )

    def test_reset(self):
        """Перевіряємо очищення налаштувань."""
        self.config.set("theme", "light")
        self.config.reset()
        self.assertIsNone(self.config.get("theme"))


if __name__ == "__main__":
    unittest.main()
