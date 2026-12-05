import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.7 Notifier.py"

специфікація = importlib.util.spec_from_file_location(
    "notifier_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Transport = модуль.Transport
FakeTransport = модуль.FakeTransport
Notifier = модуль.Notifier


class TestNotifier(unittest.TestCase):

    def test_abstract_transport(self):
        with self.assertRaises(TypeError):
            Transport()

    def test_fake_transport(self):
        transport = FakeTransport()
        transport.send("Тест")

        self.assertEqual(transport.messages, ["Тест"])

    def test_notifier_sends_message(self):
        transport = FakeTransport()
        notifier = Notifier(transport)

        notifier.notify("Привіт")

        self.assertEqual(transport.messages, ["Привіт"])

    def test_multiple_messages(self):
        transport = FakeTransport()
        notifier = Notifier(transport)

        notifier.notify("Перше")
        notifier.notify("Друге")

        self.assertEqual(len(transport.messages), 2)

    def test_invalid_transport(self):
        with self.assertRaises(TypeError):
            Notifier("не транспорт")


if __name__ == "__main__":
    unittest.main()
