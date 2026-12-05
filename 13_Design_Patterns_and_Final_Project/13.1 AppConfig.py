class AppConfig:
    """Singleton — єдиний об'єкт налаштувань програми."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}

        return cls._instance

    def set(self, key, value):
        """Зберігає налаштування."""
        self.settings[key] = value

    def get(self, key, default=None):
        """Повертає налаштування."""
        return self.settings.get(key, default)

    def reset(self):
        """Очищає налаштування для тестів."""
        self.settings.clear()


# Тести
config1 = AppConfig()
config1.reset()

config1.set("theme", "dark")
config2 = AppConfig()

assert config1 is config2
assert config2.get("theme") == "dark"
assert config1.get("language", "uk") == "uk"

config1.reset()
assert config2.get("theme") is None

print("13.1 — усі тести пройдено")
