import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.3 Storage.py"

специфікація = importlib.util.spec_from_file_location(
    "storage_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Storage = модуль.Storage
MemoryStorage = модуль.MemoryStorage
CountingStorage = модуль.CountingStorage
backup = модуль.backup


class TestStorage(unittest.TestCase):

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Storage()

    def test_save_and_load(self):
        storage = MemoryStorage()
        storage.save("name", "Олена")

        self.assertEqual(storage.load("name"), "Олена")

    def test_missing_key(self):
        storage = MemoryStorage()

        with self.assertRaises(KeyError):
            storage.load("unknown")

    def test_counting_storage(self):
        storage = CountingStorage(MemoryStorage())

        storage.save("age", 20)
        storage.load("age")

        self.assertEqual(storage.count, 2)

    def test_backup(self):
        source = MemoryStorage()
        destination = MemoryStorage()

        source.save("name", "Іван")
        source.save("age", 25)

        backup(source, destination)

        self.assertEqual(destination.load("name"), "Іван")
        self.assertEqual(destination.load("age"), 25)


if __name__ == "__main__":
    unittest.main()
