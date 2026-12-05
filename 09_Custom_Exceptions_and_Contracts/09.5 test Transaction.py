import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.5 Transaction.py"

специфікація = importlib.util.spec_from_file_location(
    "transaction_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Database = модуль.Database
Transaction = модуль.Transaction


class TestTransaction(unittest.TestCase):

    def setUp(self):
        self.db = Database()
        self.db.data = {"balance": 100}

    def test_successful_transaction(self):
        with Transaction(self.db) as db:
            db.data["balance"] = 200

        self.assertEqual(self.db.data["balance"], 200)

    def test_rollback_after_error(self):
        with self.assertRaises(ValueError):
            with Transaction(self.db) as db:
                db.data["balance"] = 500
                raise ValueError("Помилка")

        self.assertEqual(self.db.data["balance"], 100)

    def test_exception_is_not_suppressed(self):
        with self.assertRaises(ZeroDivisionError):
            with Transaction(self.db):
                10 / 0

    def test_new_key_is_removed_after_rollback(self):
        with self.assertRaises(ValueError):
            with Transaction(self.db) as db:
                db.data["new"] = "value"
                raise ValueError("Скасувати")

        self.assertNotIn("new", self.db.data)

    def test_nested_data_is_restored(self):
        self.db.data = {"user": {"age": 20}}

        with self.assertRaises(ValueError):
            with Transaction(self.db) as db:
                db.data["user"]["age"] = 30
                raise ValueError("Скасувати")

        self.assertEqual(self.db.data["user"]["age"], 20)


if __name__ == "__main__":
    unittest.main()
