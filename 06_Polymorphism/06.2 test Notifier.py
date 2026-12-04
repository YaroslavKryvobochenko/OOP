import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.2 Notifier.py"

специфікація = importlib.util.spec_from_file_location(
    "notifier_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Notifier = модуль.Notifier
EmailNotifier = модуль.EmailNotifier
SmsNotifier = модуль.SmsNotifier
PushNotifier = модуль.PushNotifier
broadcast = модуль.broadcast


class TestNotifier(unittest.TestCase):
    def test_email(self):
        notifier = EmailNotifier()
        result = notifier.send("ivan@mail.com", "Привіт")

        self.assertIn("Email", result)
        self.assertIn("Привіт", result)

    def test_sms_limit(self):
        notifier = SmsNotifier()
        result = notifier.send("123456", "Це дуже довге повідомлення")

        self.assertIn("Це дуже довге повід", result)

    def test_push(self):
        notifier = PushNotifier()
        result = notifier.send("Іван", "Нове повідомлення")

        self.assertIn("Push", result)

    def test_broadcast(self):
        notifiers = [
            EmailNotifier(),
            SmsNotifier(),
            PushNotifier()
        ]

        result = broadcast(notifiers, "Іван", "Привіт")

        self.assertEqual(len(result), 3)

    def test_empty_list(self):
        self.assertEqual(broadcast([], "Іван", "Привіт"), [])


if __name__ == "__main__":
    unittest.main()
