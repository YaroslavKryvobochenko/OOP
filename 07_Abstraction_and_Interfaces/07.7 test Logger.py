import importlib.util
from pathlib import Path
import unittest
from io import StringIO

шлях = Path(__file__).parent / "07.7 Logger.py"

специфікація = importlib.util.spec_from_file_location(
    "logger_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Logger = модуль.Logger
ListLogger = модуль.ListLogger
StreamLogger = модуль.StreamLogger
NullLogger = модуль.NullLogger
OrderService = модуль.OrderService


class TestLogger(unittest.TestCase):

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Logger()

    def test_list_logger(self):
        logger = ListLogger()
        logger.log("INFO", "Тест")

        self.assertEqual(logger.messages, ["[INFO] Тест"])

    def test_stream_logger(self):
        stream = StringIO()
        logger = StreamLogger(stream)

        logger.log("INFO", "Тест")

        self.assertEqual(stream.getvalue(), "[INFO] Тест\n")

    def test_successful_order(self):
        logger = ListLogger()
        service = OrderService(logger)

        result = service.place_order(100)

        self.assertTrue(result)
        self.assertIn("INFO", logger.messages[0])

    def test_invalid_order(self):
        logger = ListLogger()
        service = OrderService(logger)

        result = service.place_order(0)

        self.assertFalse(result)
        self.assertIn("ERROR", logger.messages[0])

    def test_null_logger(self):
        logger = NullLogger()
        service = OrderService(logger)

        self.assertTrue(service.place_order(100))


if __name__ == "__main__":
    unittest.main()
