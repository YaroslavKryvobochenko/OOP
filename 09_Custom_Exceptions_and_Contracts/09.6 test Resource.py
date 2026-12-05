import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "09.6 Resource.py"

специфікація = importlib.util.spec_from_file_location(
    "resource_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Resource = модуль.Resource
opened = модуль.opened


class TestResource(unittest.TestCase):

    def test_resource_opens_and_closes(self):
        log = []

        with Resource("file", log) as resource:
            self.assertTrue(resource.opened)

        self.assertFalse(resource.opened)
        self.assertEqual(
            log,
            ["open: file", "close: file"]
        )

    def test_nested_resources(self):
        log = []

        with Resource("first", log):
            with Resource("second", log):
                log.append("work")

        self.assertEqual(
            log,
            [
                "open: first",
                "open: second",
                "work",
                "close: second",
                "close: first"
            ]
        )

    def test_resource_closes_after_error(self):
        log = []

        with self.assertRaises(ValueError):
            with Resource("file", log):
                raise ValueError("Помилка")

        self.assertEqual(log[-1], "close: file")

    def test_opened_context_manager(self):
        log = []

        with opened("data", log) as name:
            self.assertEqual(name, "data")

        self.assertEqual(
            log,
            ["open: data", "close: data"]
        )

    def test_opened_closes_after_error(self):
        log = []

        with self.assertRaises(RuntimeError):
            with opened("data", log):
                raise RuntimeError("Помилка")

        self.assertEqual(log[-1], "close: data")


if __name__ == "__main__":
    unittest.main()
