import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.4 Payment.py"

специфікація = importlib.util.spec_from_file_location(
    "payment_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Card = модуль.Card
PayPal = модуль.PayPal
Crypto = модуль.Crypto
cheapest = модуль.cheapest


class TestPayment(unittest.TestCase):
    def test_card_fee(self):
        total, fee = Card().pay(1000)
        self.assertAlmostEqual(fee, 15)
        self.assertAlmostEqual(total, 1015)

    def test_paypal_fee(self):
        total, fee = PayPal().pay(1000)
        self.assertAlmostEqual(fee, 35)
        self.assertAlmostEqual(total, 1035)

    def test_crypto_fee(self):
        total, fee = Crypto().pay(1000)
        self.assertAlmostEqual(fee, 5)

    def test_cheapest(self):
        methods = [Card(), PayPal(), Crypto()]
        self.assertIsInstance(cheapest(methods, 1000), Crypto)

    def test_empty_methods(self):
        self.assertIsNone(cheapest([], 1000))

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            Card().pay(0)


if __name__ == "__main__":
    unittest.main()
