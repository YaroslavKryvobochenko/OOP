class Config:
    """Клас для зберігання налаштувань."""

    defaults = {
        "language": "uk",
        "theme": "light",
        "volume": 50
    }

    def __init__(self, settings=None):
        """Створює налаштування."""
        if settings is None:
            self.settings = {}
        else:
            self.settings = settings.copy()

    def get(self, key):
        """Повертає значення налаштування."""
        if key in self.settings:
            return self.settings[key]

        return self.defaults.get(key)


if __name__ == "__main__":
    config1 = Config({"theme": "dark"})
    config2 = Config({"language": "en"})

    print(config1.get("theme"))
    print(config1.get("language"))
    print(config2.get("language"))

    config1.settings["volume"] = 80

    print("Гучність першого:", config1.get("volume"))
    print("Гучність другого:", config2.get("volume"))
