import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.4 Retry.py"

специфікація = importlib.util.spec_from_file_location(
    "retry_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

RetryError = модуль.RetryError
retry = модуль.retry


class TestRetry(unittest.TestCase):

    def test_success_first_time(self):
        result = retry(lambda: 10, 3, (ValueError,))

        self.assertEqual(result, 10)

    def test_success_after_errors(self):
        calls = {"count": 0}

        def unstable():
            calls["count"] += 1

            if calls["count"] < 3:
                raise ValueError("Помилка")

            return "Готово"

        result = retry(unstable, 3, (ValueError,))

        self.assertEqual(result, "Готово")
        self.assertEqual(calls["count"], 3)

    def test_all_attempts_failed(self):
        def unstable():
            raise ValueError("Помилка")

        with self.assertRaises(RetryError) as error:
            retry(unstable, 3, (ValueError,))

        self.assertEqual(len(error.exception.errors), 3)

    def test_wrong_exception_is_not_caught(self):
        def unstable():
            raise TypeError("Інша помилка")

        with self.assertRaises(TypeError):
            retry(unstable, 3, (ValueError,))

    def test_invalid_attempts(self):
        with self.assertRaises(ValueError):
            retry(lambda: 1, 0, (ValueError,))


if __name__ == "__main__":
    unittest.main()
