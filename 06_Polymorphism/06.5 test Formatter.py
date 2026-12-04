import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.5 Formatter.py"

специфікація = importlib.util.spec_from_file_location(
    "formatter_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

UpperFormatter = модуль.UpperFormatter
ReverseFormatter = модуль.ReverseFormatter
TrimFormatter = модуль.TrimFormatter
CensorFormatter = модуль.CensorFormatter
Pipeline = модуль.Pipeline


class TestFormatter(unittest.TestCase):
    def test_upper(self):
        self.assertEqual(UpperFormatter().format("hello"), "HELLO")

    def test_reverse(self):
        self.assertEqual(ReverseFormatter().format("hello"), "olleh")

    def test_trim(self):
        self.assertEqual(TrimFormatter().format("  hello  "), "hello")

    def test_censor(self):
        formatter = CensorFormatter(["погано"])
        self.assertEqual(formatter.format("це погано"), "це ******")

    def test_pipeline(self):
        pipeline = Pipeline([
            TrimFormatter(),
            UpperFormatter()
        ])

        self.assertEqual(pipeline.format("  hello  "), "HELLO")

    def test_empty_pipeline(self):
        pipeline = Pipeline([])
        self.assertEqual(pipeline.format("hello"), "hello")


if __name__ == "__main__":
    unittest.main()
