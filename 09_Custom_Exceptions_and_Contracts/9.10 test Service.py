import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.10 Service.py"

специфікація = importlib.util.spec_from_file_location(
    "service_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Repository = модуль.Repository
UserService = модуль.UserService
NotFoundError = модуль.NotFoundError
UserNotFoundError = модуль.UserNotFoundError
BatchError = модуль.BatchError
process_all = модуль.process_all


class TestService(unittest.TestCase):

    def setUp(self):
        self.repository = Repository({
            1: "Олена",
            2: "Іван"
        })
        self.service = UserService(self.repository)

    def test_get_user(self):
        self.assertEqual(self.service.get_user(1), "Олена")

    def test_repository_not_found(self):
        with self.assertRaises(NotFoundError):
            self.repository.get(10)

    def test_service_error_chain(self):
        with self.assertRaises(UserNotFoundError) as error:
            self.service.get_user(10)

        self.assertEqual(error.exception.user_id, 10)
        self.assertIsInstance(error.exception.__cause__, NotFoundError)

    def test_process_all(self):
        result = process_all([1, 2, 3], lambda x: x * 2)

        self.assertEqual(result, [2, 4, 6])

    def test_batch_error(self):
        def check(value):
            if value < 0:
                raise ValueError("Від'ємне число")

            return value

        with self.assertRaises(BatchError) as error:
            process_all([1, -2, 3, -4], check)

        self.assertEqual(len(error.exception.errors), 2)

    def test_all_elements_are_processed(self):
        processed = []

        def check(value):
            processed.append(value)

            if value == 2:
                raise ValueError("Помилка")

            return value

        with self.assertRaises(BatchError):
            process_all([1, 2, 3], check)

        self.assertEqual(processed, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
