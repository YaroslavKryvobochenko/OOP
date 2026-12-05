
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.9 State.py"

spec = importlib.util.spec_from_file_location("state", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestState(unittest.TestCase):
    """Перевіряє переходи між станами."""

    def setUp(self):
        self.order = module.Order()

    def test_initial_state(self):
        self.assertEqual(self.order.status(), "NewState")

    def test_normal_transitions(self):
        self.order.pay()
        self.assertEqual(self.order.status(), "PaidState")

        self.order.ship()
        self.assertEqual(self.order.status(), "ShippedState")

        self.order.deliver()
        self.assertEqual(self.order.status(), "DeliveredState")

    def test_cancel_new_order(self):
        self.order.cancel()
        self.assertEqual(self.order.status(), "CancelledState")

    def test_cancel_paid_order(self):
        self.order.pay()
        self.order.cancel()
        self.assertEqual(self.order.status(), "CancelledState")

    def test_cannot_ship_new_order(self):
        with self.assertRaises(module.InvalidTransition):
            self.order.ship()

    def test_cannot_cancel_shipped_order(self):
        self.order.pay()
        self.order.ship()

        with self.assertRaises(module.InvalidTransition):
            self.order.cancel()


if __name__ == "__main__":
    unittest.main()
