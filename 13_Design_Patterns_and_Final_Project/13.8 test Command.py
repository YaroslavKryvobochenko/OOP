
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.8 Command.py"

spec = importlib.util.spec_from_file_location("command", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestCommand(unittest.TestCase):
    """Перевіряє виконання команд."""

    def setUp(self):
        self.editor = module.TextEditor()
        self.history = module.History()

    def test_insert(self):
        command = module.InsertCommand(self.editor, 0, "Hello")
        self.history.execute(command)
        self.assertEqual(self.editor.text, "Hello")

    def test_undo(self):
        command = module.InsertCommand(self.editor, 0, "Hello")
        self.history.execute(command)
        self.history.undo()
        self.assertEqual(self.editor.text, "")

    def test_redo(self):
        command = module.InsertCommand(self.editor, 0, "Hello")
        self.history.execute(command)
        self.history.undo()
        self.history.redo()
        self.assertEqual(self.editor.text, "Hello")

    def test_delete_and_undo(self):
        self.editor.text = "Hello"
        command = module.DeleteCommand(self.editor, 0, 2)

        self.history.execute(command)
        self.assertEqual(self.editor.text, "llo")

        self.history.undo()
        self.assertEqual(self.editor.text, "Hello")

    def test_empty_history(self):
        self.history.undo()
        self.history.redo()
        self.assertEqual(self.editor.text, "")


if __name__ == "__main__":
    unittest.main()
