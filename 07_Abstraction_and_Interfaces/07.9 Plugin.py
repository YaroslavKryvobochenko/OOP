from abc import ABC, abstractmethod


class Plugin(ABC):
    """Абстрактний клас плагіна."""

    @property
    @abstractmethod
    def name(self):
        """Повертає назву плагіна."""
        pass

    @abstractmethod
    def run(self, data):
        """Обробляє дані."""
        pass


class UpperPlugin(Plugin):
    """Плагін перетворення тексту на великі літери."""

    @property
    def name(self):
        return "UpperPlugin"

    def run(self, data):
        return data.upper()


class ReversePlugin(Plugin):
    """Плагін перевертання тексту."""

    @property
    def name(self):
        return "ReversePlugin"

    def run(self, data):
        return data[::-1]


class PluginManager:
    """Менеджер реєстрації та запуску плагінів."""

    def __init__(self):
        self.plugins = []

    def register(self, cls):
        """Реєструє клас плагіна."""
        if not isinstance(cls, type) or not issubclass(cls, Plugin):
            raise TypeError("Можна реєструвати лише класи Plugin")

        self.plugins.append(cls())

    def run_all(self, data):
        """Послідовно передає дані всім плагінам."""
        result = data

        for plugin in self.plugins:
            result = plugin.run(result)

        return result


if __name__ == "__main__":
    manager = PluginManager()

    manager.register(UpperPlugin)
    manager.register(ReversePlugin)

    print(manager.run_all("hello"))
