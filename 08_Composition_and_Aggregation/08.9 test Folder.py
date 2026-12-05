import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.9 Folder.py"

специфікація = importlib.util.spec_from_file_location(
    "folder_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

File = модуль.File
Folder = модуль.Folder


class TestFolder(unittest.TestCase):

    def setUp(self):
        self.root = Folder("root")
        self.docs = Folder("docs")

        self.root.add(self.docs)
        self.docs.add(File("notes.txt", 10))
        self.docs.add(File("report.pdf", 20))

    def test_total_size(self):
        self.assertEqual(self.root.total_size(), 30)

    def test_count_files(self):
        self.assertEqual(self.root.count_files(), 2)

    def test_find_file(self):
        self.assertEqual(
            self.root.find("notes.txt"),
            "root/docs/notes.txt"
        )

    def test_find_missing(self):
        self.assertIsNone(self.root.find("unknown.txt"))

    def test_empty_folder(self):
        folder = Folder("empty")

        self.assertEqual(folder.total_size(), 0)
        self.assertEqual(folder.count_files(), 0)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            File("bad.txt", -1)

    def test_circular_folder(self):
        child = Folder("child")
        self.root.add(child)

        with self.assertRaises(ValueError):
            child.add(self.root)


if __name__ == "__main__":
    unittest.main()
