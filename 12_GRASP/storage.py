"""Сховища даних та резервне копіювання."""
from abc import ABC, abstractmethod

class Storage(ABC):
    """Інтерфейс сховища."""
    @abstractmethod
    def save(self, key, value): pass
    @abstractmethod
    def load(self, key): pass
    @abstractmethod
    def delete(self, key): pass
    @abstractmethod
    def keys(self): pass

class MemoryStorage(Storage):
    """Зберігає дані у словнику."""
    def __init__(self):
        self.data = {}

    def save(self, key, value):
        self.data[key] = value

    def load(self, key):
        return self.data[key]

    def delete(self, key):
        del self.data[key]

    def keys(self):
        return list(self.data.keys())

class CountingStorage(Storage):
    """Обгортка, яка рахує виклики операцій."""
    def __init__(self, storage):
        if not isinstance(storage, Storage):
            raise TypeError("Потрібен об'єкт Storage")
        self.storage = storage
        self.counts = {"save": 0, "load": 0, "delete": 0, "keys": 0}

    def save(self, key, value):
        self.counts["save"] += 1
        return self.storage.save(key, value)

    def load(self, key):
        self.counts["load"] += 1
        return self.storage.load(key)

    def delete(self, key):
        self.counts["delete"] += 1
        return self.storage.delete(key)

    def keys(self):
        self.counts["keys"] += 1
        return self.storage.keys()

def backup(src, dst):
    """Копіює всі записи з одного сховища в інше."""
    if not isinstance(src, Storage) or not isinstance(dst, Storage):
        raise TypeError("Обидва аргументи мають бути Storage")
    for key in src.keys():
        dst.save(key, src.load(key))

if __name__ == "__main__":
    source, target = MemoryStorage(), CountingStorage(MemoryStorage())
    source.save("user", "Артем")
    backup(source, target)
    print(target.load("user"), target.counts)
