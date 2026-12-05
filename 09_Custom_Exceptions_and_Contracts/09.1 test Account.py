import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.1 Account.py"

специфікація = importlib.util.spec_from_file_location(
    "account_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Account = модуль.Account
BankError = модуль.BankError
InsufficientFundsError = модуль.InsufficientFundsError
AccountClosedError = модуль.AccountClosedError


class TestAccount(unittest.TestCase):

    def test_deposit_and_withdraw(self):
        account = Account(100)

        account.deposit(50)
        account.withdraw(30)

        self.assertEqual(account.balance, 120)

    def test_insufficient_funds(self):
        account = Account(100)

        with self.assertRaises(InsufficientFundsError) as error:
            account.withdraw(200)

        self.assertEqual(error.exception.balance, 100)
        self.assertEqual(error.exception.needed, 200)

    def test_closed_account(self):
        account = Account(100)
        account.close()

        with self.assertRaises(AccountClosedError):
            account.deposit(50)

    def test_common_exception(self):
        account = Account(10)

        try:
            account.withdraw(20)
        except BankError:
            result = "Помилку перехоплено"

        self.assertEqual(result, "Помилку перехоплено")

    def test_invalid_amount(self):
        account = Account(100)

        with self.assertRaises(ValueError):
            account.deposit(0)


if __name__ == "__main__":
    unittest.main()
