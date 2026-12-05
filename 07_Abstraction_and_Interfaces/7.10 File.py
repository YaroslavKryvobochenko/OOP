from abc import ABC, abstractmethod


class Readable(ABC):
    """Інтерфейс об'єкта для читання."""

    @abstractmethod
    def read(self):
        """Повертає текст."""
        pass


class Writable(ABC):
    """Інтерфейс об'єкта для запису."""

    @abstractmethod
    def write(self, text):
        """Записує текст."""
        pass


class MemoryFile(Readable, Writable):
    """Файл, який підтримує читання та запис."""

    def __init__(self, text=""):
        self.text = text

    def read(self):
        return self.text

    def write(self, text):
        self.text = text


class ReadOnlyFile(Readable):
    """Файл лише для читання."""

    def __init__(self, text):
        self.text = text

    def read(self):
        return self.text


def copy(src, dst):
    """Копіює текст з одного об'єкта в інший."""
    if not isinstance(src, Readable):
        raise TypeError("Джерело не підтримує читання")

    if not isinstance(dst, Writable):
        raise TypeError("Ціль не підтримує запис")

    dst.write(src.read())


if __name__ == "__main__":
    source = ReadOnlyFile("Привіт, світе!")
    destination = MemoryFile()

    copy(source, destination)

    print(destination.read())
