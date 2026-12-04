import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.9 Stack.py"

специфікація = importlib.util.spec_from_file_location(
    "stack_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Stack = модуль.Stack
LimitedStack = модуль.LimitedStack
CountingStack = модуль.CountingStack


class TestStack(unittest.TestCase):
    def test_stack_push_pop(self):
        stack = Stack()
        stack.push(10)
        self.assertEqual(stack.pop(), 10)

    def test_empty_stack(self):
        stack = Stack()

        with self.assertRaises(IndexError):
            stack.pop()

    def test_limited_stack(self):
        stack = LimitedStack(2)
        stack.push(10)
        stack.push(20)

        with self.assertRaises(OverflowError):
            stack.push(30)

    def test_counting_stack(self):
        stack = CountingStack(3)
        stack.push(10)
        stack.push(20)

        self.assertEqual(stack.push_count, 2)

    def test_failed_push_not_counted(self):
        stack = CountingStack(1)
        stack.push(10)

        with self.assertRaises(OverflowError):
            stack.push(20)

        self.assertEqual(stack.push_count, 1)

    def test_inheritance(self):
        stack = CountingStack(3)
        self.assertIsInstance(stack, LimitedStack)
        self.assertIsInstance(stack, Stack)


if __name__ == "__main__":
    unittest.main()
