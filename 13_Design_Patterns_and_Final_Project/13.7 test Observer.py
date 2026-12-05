
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.7 Observer.py"

spec = importlib.util.spec_from_file_location("observer", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestObserver(unittest.TestCase):
    """Перевіряє роботу Observer."""

    def setUp(self):
        self.stock = module.Stock("AAPL", 100)
        self.logger = module.PriceLogger()
        self.alert = module.AlertObserver(120)

        self.stock.attach(self.logger)
        self.stock.attach(self.alert)

    def test_price_history(self):
        self.stock.set_price(110)
        self.assertEqual(self.logger.history, [("AAPL", 110)])

    def test_alert(self):
        self.stock.set_price(130)
        self.assertEqual(len(self.alert.alerts), 1)

    def test_no_alert_below_threshold(self):
        self.stock.set_price(110)
        self.assertEqual(self.alert.alerts, [])

    def test_detach(self):
        self.stock.detach(self.logger)
        self.stock.set_price(110)
        self.assertEqual(self.logger.history, [])

    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            self.stock.set_price(-10)


if __name__ == "__main__":
    unittest.main()
