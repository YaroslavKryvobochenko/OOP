import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.5 Account.py"

специфікація = importlib.util.spec_from_file_location(
    "account_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Account = модуль.Account
SavingsAccount = модуль.SavingsAccount
CheckingAccount = модуль.CheckingAccount


class TestAccount(unittest.TestCase):
    def test_withdraw(self):
        account = Account(1000)
        account.withdraw(300)
        self.assertEqual(account.balance, 700)

    def test_add_interest(self):
        account = SavingsAccount(1000, 10)
        account.add_interest()
        self.assertEqual(account.balance, 1100)

    def test_checking_overdraft(self):
        account = CheckingAccount(500, 300)
        account.withdraw(700)
        self.assertEqual(account.balance, -200)

    def test_overdraft_limit(self):
        account = CheckingAccount(500, 300)

        with self.assertRaises(ValueError):
            account.withdraw(801)

    def test_inheritance(self):
        account = SavingsAccount(1000, 5)
        self.assertIsInstance(account, Account)


if __name__ == "__main__":
    unittest.main()
