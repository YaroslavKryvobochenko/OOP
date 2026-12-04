import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.10 Email.py"

специфікація = importlib.util.spec_from_file_location(
    "email_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Email = модуль.Email


class TestEmail(unittest.TestCase):

    def test_address(self):
        пошта = Email("ivan@gmail.com")

        self.assertEqual(пошта.address, "ivan@gmail.com")

    def test_user(self):
        пошта = Email("ivan@gmail.com")

        self.assertEqual(пошта.user, "ivan")

    def test_domain(self):
        пошта = Email("ivan@gmail.com")

        self.assertEqual(пошта.domain, "gmail.com")

    def test_invalid_address(self):
        with self.assertRaises(ValueError):
            Email("ivan.gmail.com")

    def test_empty_user(self):
        with self.assertRaises(ValueError):
            Email("@gmail.com")

    def test_empty_domain(self):
        with self.assertRaises(ValueError):
            Email("ivan@")


if __name__ == "__main__":
    unittest.main()
