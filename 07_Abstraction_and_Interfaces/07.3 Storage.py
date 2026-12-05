from abc import ABC, abstractmethod


class Storage(ABC):
    """Абстрактний інтерфейс сховища."""

    @abstractmethod
    def save(self, key, value):
        """Зберігає значення."""
        pass

    @abstractmethod
    def load(self, key):
        """Завантажує значення."""
        pass

    @abstractmethod
    def delete(self, key):
        """Видаляє значення."""
        pass

    @abstractmethod
    def keys(self):
        """Повертає список ключів."""
        pass


class MemoryStorage(Storage):
    """Сховище даних у пам'яті."""

    def __init__(self):
        self.data = {}

    def save(self, key, value):
        self.data[key] = value

    def load(self, key):
        if key not in self.data:
            raise KeyError(key)

        return self.data[key]

    def delete(self, key):
        if key not in self.data:
            raise KeyError(key)

        del self.data[key]

    def keys(self):
        return list(self.data.keys())


class CountingStorage(Storage):
    """Сховище-обгортка, яке рахує операції."""

    def __init__(self, storage):
        self.storage = storage
        self.count = 0

    def save(self, key, value):
        self.count += 1
        self.storage.save(key, value)

    def load(self, key):
        self.count += 1
        return self.storage.load(key)

    def delete(self, key):
        self.count += 1
        self.storage.delete(key)

    def keys(self):
        self.count += 1
        return self.storage.keys()


def backup(src, dst):
    """Копіює всі дані з одного сховища в інше."""
    for key in src.keys():
        dst.save(key, src.load(key))


if __name__ == "__main__":
    source = MemoryStorage()
    source.save("name", "Олена")
    source.save("age", 20)

    destination = CountingStorage(MemoryStorage())

    backup(source, destination)

    print(destination.load("name"))
    print("Кількість операцій:", destination.count)
