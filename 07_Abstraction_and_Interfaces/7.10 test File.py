import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.10 File.py"

специфікація = importlib.util.spec_from_file_location(
    "file_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Readable = модуль.Readable
Writable = модуль.Writable
MemoryFile = модуль.MemoryFile
ReadOnlyFile = модуль.ReadOnlyFile
copy = модуль.copy


class TestFile(unittest.TestCase):

    def test_abstract_classes(self):
        with self.assertRaises(TypeError):
            Readable()

        with self.assertRaises(TypeError):
            Writable()

    def test_memory_file(self):
        file = MemoryFile("Привіт")

        self.assertEqual(file.read(), "Привіт")

        file.write("Новий текст")

        self.assertEqual(file.read(), "Новий текст")

    def test_read_only_file(self):
        file = ReadOnlyFile("Текст")

        self.assertEqual(file.read(), "Текст")
        self.assertFalse(isinstance(file, Writable))

    def test_copy(self):
        source = ReadOnlyFile("Тест")
        destination = MemoryFile()

        copy(source, destination)

        self.assertEqual(destination.read(), "Тест")

    def test_invalid_source(self):
        source = object()
        destination = MemoryFile()

        with self.assertRaises(TypeError):
            copy(source, destination)

    def test_invalid_destination(self):
        source = ReadOnlyFile("Тест")
        destination = ReadOnlyFile("Інший текст")

        with self.assertRaises(TypeError):
            copy(source, destination)


if __name__ == "__main__":
    unittest.main()
