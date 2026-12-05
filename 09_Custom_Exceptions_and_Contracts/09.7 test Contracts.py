import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.7 Contracts.py"

специфікація = importlib.util.spec_from_file_location(
    "contracts_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

ContractError = модуль.ContractError
isqrt = модуль.isqrt
Stack = модуль.Stack


class TestContracts(unittest.TestCase):

    def test_isqrt_exact_square(self):
        self.assertEqual(isqrt(25), 5)

    def test_isqrt_not_exact_square(self):
        self.assertEqual(isqrt(30), 5)

    def test_isqrt_zero(self):
        self.assertEqual(isqrt(0), 0)

    def test_isqrt_negative(self):
        with self.assertRaises(ContractError):
            isqrt(-5)

    def test_stack_pop(self):
        stack = Stack()
        stack.push("A")

        self.assertEqual(stack.pop(), "A")

    def test_stack_pop_empty(self):
        stack = Stack()

        with self.assertRaises(ContractError):
            stack.pop()


if __name__ == "__main__":
    unittest.main()
