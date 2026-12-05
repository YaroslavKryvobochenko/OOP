import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.8 OrderService.py"

spec = importlib.util.spec_from_file_location("order_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

OrderService = module.OrderService
InMemoryRepository = module.InMemoryRepository
FakeNotifier = module.FakeNotifier


class TestOrderService(unittest.TestCase):

    def setUp(self):
        self.repository = InMemoryRepository()
        self.notifier = FakeNotifier()

        self.service = OrderService(
            self.repository,
            self.notifier
        )

    def test_order_is_saved(self):
        self.service.create_order("Замовлення №1")

        self.assertEqual(
            self.repository.orders,
            ["Замовлення №1"]
        )

    def test_notification_is_sent(self):
        self.service.create_order("Замовлення №2")

        self.assertEqual(
            self.notifier.messages,
            ["Замовлення створено: Замовлення №2"]
        )

    def test_returns_order(self):
        result = self.service.create_order("Замовлення №3")

        self.assertEqual(result, "Замовлення №3")

    def test_empty_order(self):
        self.service.create_order("")

        self.assertEqual(self.repository.orders, [""])
        self.assertEqual(
            self.notifier.messages,
            ["Замовлення створено: "]
        )


if __name__ == "__main__":
    unittest.main()
