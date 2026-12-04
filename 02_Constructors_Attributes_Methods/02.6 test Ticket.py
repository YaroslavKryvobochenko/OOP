import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.6 Ticket.py"
специфікація = importlib.util.spec_from_file_location("ticket", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Ticket = модуль.Ticket


class TestTicket(unittest.TestCase):

    def setUp(self):
        Ticket.count = 0

    def test_ticket_id(self):
        квиток1 = Ticket("Кіно")
        квиток2 = Ticket("Концерт")

        self.assertEqual(квиток1.id, 1)
        self.assertEqual(квиток2.id, 2)

    def test_created(self):
        Ticket("Кіно")
        Ticket("Театр")
        Ticket("Концерт")

        self.assertEqual(Ticket.created(), 3)

    def test_ticket_name(self):
        квиток = Ticket("Концерт")
        self.assertEqual(квиток.name, "Концерт")


if __name__ == "__main__":
    unittest.main()
