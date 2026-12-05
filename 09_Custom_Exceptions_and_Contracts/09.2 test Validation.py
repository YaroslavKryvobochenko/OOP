import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.2 Validation.py"

специфікація = importlib.util.spec_from_file_location(
    "validation_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

ValidationError = модуль.ValidationError
validate_user = модуль.validate_user
collect_errors = модуль.collect_errors


class TestValidation(unittest.TestCase):

    def test_valid_user(self):
        user = {
            "name": "Олена",
            "age": 25,
            "email": "olena@example.com"
        }

        self.assertTrue(validate_user(user))

    def test_empty_name(self):
        user = {
            "name": "",
            "age": 25,
            "email": "test@example.com"
        }

        with self.assertRaises(ValidationError) as error:
            validate_user(user)

        self.assertEqual(error.exception.field, "name")

    def test_invalid_age(self):
        user = {
            "name": "Олена",
            "age": 200,
            "email": "test@example.com"
        }

        with self.assertRaises(ValidationError) as error:
            validate_user(user)

        self.assertEqual(error.exception.field, "age")

    def test_invalid_email(self):
        user = {
            "name": "Олена",
            "age": 25,
            "email": "wrong"
        }

        with self.assertRaises(ValidationError) as error:
            validate_user(user)

        self.assertEqual(error.exception.field, "email")

    def test_collect_all_errors(self):
        user = {
            "name": "",
            "age": 200,
            "email": "wrong"
        }

        errors = collect_errors(user)

        self.assertEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
