
import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "02.9 Pizza.py"
специфікація = importlib.util.spec_from_file_location("pizza", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Pizza = модуль.Pizza


class TestPizza(unittest.TestCase):

    def test_default_size(self):
        піца = Pizza()
        self.assertEqual(піца.size, 30)

    def test_add_topping(self):
        піца = Pizza()
        результат = піца.add("Сир")

        self.assertEqual(піца.toppings, ["Сир"])
        self.assertIs(результат, піца)

    def test_price(self):
        піца = Pizza(30)
        піца.add("Сир").add("Гриби")

        self.assertEqual(піца.price(), 170)

    def test_separate_toppings(self):
        піца1 = Pizza()
        піца2 = Pizza()

        піца1.add("Сир")

        self.assertEqual(піца1.toppings, ["Сир"])
        self.assertEqual(піца2.toppings, [])


if __name__ == "__main__":
    unittest.main()
