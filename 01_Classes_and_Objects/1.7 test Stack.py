"""Тести до задачі 1.7."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Stack
шлях = Path(__file__).parent / "1.7 Stack.py"

специфікація = importlib.util.spec_from_file_location(
    "stack_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Stack = модуль.Stack


class TestStack(unittest.TestCase):
    """Тести класу Stack."""

    def test_push_and_size(self):
        """Перевірка додавання елементів."""
        стек = Stack()
        стек.push(10)
        стек.push(20)

        self.assertEqual(стек.size(), 2)

    def test_pop(self):
        """Перевірка видалення елемента."""
        стек = Stack()
        стек.push(10)
        стек.push(20)

        self.assertEqual(стек.pop(), 20)

    def test_peek(self):
        """Перевірка перегляду останнього елемента."""
        стек = Stack()
        стек.push(10)
        стек.push(20)

        self.assertEqual(стек.peek(), 20)
        self.assertEqual(стек.size(), 2)

    def test_empty_stack(self):
        """Перевірка порожнього стека."""
        стек = Stack()

        self.assertTrue(стек.is_empty())
        self.assertIsNone(стек.pop())
        self.assertIsNone(стек.peek())


if __name__ == "__main__":
    unittest.main()
