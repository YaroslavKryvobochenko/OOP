import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.1 BankAccount.py"

специфікація = importlib.util.spec_from_file_location(
    "bank_account", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

BankAccount = модуль.BankAccount


class TestBankAccount(unittest.TestCase):

    def test_deposit(self):
        рахунок = BankAccount("Іван", 100)
        рахунок.deposit(50)

        self.assertEqual(рахунок.balance, 150)

    def test_withdraw(self):
        рахунок = BankAccount("Олена", 200)
        рахунок.withdraw(50)

        self.assertEqual(рахунок.balance, 150)

    def test_negative_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("Іван", -100)

    def test_withdraw_more_than_balance(self):
        рахунок = BankAccount("Іван", 100)

        with self.assertRaises(ValueError):
            рахунок.withdraw(200)

    def test_history_copy(self):
        рахунок = BankAccount("Петро", 100)
        рахунок.deposit(50)

        історія = рахунок.history()
        історія.append("Зайвий запис")

        self.assertEqual(len(рахунок.history()), 1)


if __name__ == "__main__":
    unittest.main()
