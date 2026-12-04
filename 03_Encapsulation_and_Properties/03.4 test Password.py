import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "03.4 Password.py"

специфікація = importlib.util.spec_from_file_location(
    "password", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Password = модуль.Password


class TestPassword(unittest.TestCase):

    def test_correct_password(self):
        пароль = Password("password123")

        self.assertTrue(пароль.check("password123"))

    def test_wrong_password(self):
        пароль = Password("password123")

        self.assertFalse(пароль.check("wrongpass"))

    def test_short_password(self):
        with self.assertRaises(ValueError):
            Password("123")

    def test_change_password(self):
        пароль = Password("password123")
        пароль.set("newpassword")

        self.assertTrue(пароль.check("newpassword"))
        self.assertFalse(пароль.check("password123"))


if __name__ == "__main__":
    unittest.main()
