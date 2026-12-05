import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.6 Stack.py"

специфікація = importlib.util.spec_from_file_location(
    "stack_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Stack = модуль.Stack


class TestStack(unittest.TestCase):

    def setUp(self):
        self.stack = Stack()

    def test_push_and_size(self):
        self.stack.push(10)
        self.stack.push(20)

        self.assertEqual(self.stack.size(), 2)

    def test_peek(self):
        self.stack.push("A")

        self.assertEqual(self.stack.peek(), "A")
        self.assertEqual(self.stack.size(), 1)

    def test_pop(self):
        self.stack.push("A")
        self.stack.push("B")

        self.assertEqual(self.stack.pop(), "B")
        self.assertEqual(self.stack.size(), 1)

    def test_pop_empty_stack(self):
        with self.assertRaises(IndexError):
            self.stack.pop()

    def test_peek_empty_stack(self):
        with self.assertRaises(IndexError):
            self.stack.peek()

    def test_stack_is_not_list(self):
        self.assertFalse(isinstance(self.stack, list))
        self.assertFalse(hasattr(self.stack, "append"))
        self.assertFalse(hasattr(self.stack, "sort"))


if __name__ == "__main__":
    unittest.main()
