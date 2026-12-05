import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.2 Computer.py"

специфікація = importlib.util.spec_from_file_location(
    "computer_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Computer = модуль.Computer


class TestComputer(unittest.TestCase):

    def setUp(self):
        self.computer = Computer(
            "Intel", "3.5 GHz", 8000,
            "Kingston", "16 GB", 2000,
            "Samsung", "1 TB", 3000
        )

    def test_total_price(self):
        self.assertEqual(self.computer.total_price(), 13000)

    def test_spec(self):
        result = self.computer.spec()

        self.assertIn("Intel", result)
        self.assertIn("Kingston", result)
        self.assertIn("Samsung", result)

    def test_zero_prices(self):
        computer = Computer(
            "CPU", "2 GHz", 0,
            "RAM", "8 GB", 0,
            "Disk", "500 GB", 0
        )

        self.assertEqual(computer.total_price(), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            Computer(
                "CPU", "2 GHz", -1,
                "RAM", "8 GB", 100,
                "Disk", "500 GB", 100
            )

    def test_parts_are_not_public(self):
        self.assertFalse(hasattr(self.computer, "cpu"))
        self.assertFalse(hasattr(self.computer, "ram"))
        self.assertFalse(hasattr(self.computer, "disk"))


if __name__ == "__main__":
    unittest.main()
