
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
        """Очищає налаштування."""
        self.settings.clear()


if __name__ == "__main__":
    config = AppConfig()
    config.set("theme", "dark")

    print(config.get("theme"))
