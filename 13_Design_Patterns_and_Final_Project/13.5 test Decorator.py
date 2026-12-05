
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.5 Decorator.py"

spec = importlib.util.spec_from_file_location("decorator", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestDecorator(unittest.TestCase):
    """Перевіряє декоратори напоїв."""

    def test_espresso(self):
        drink = module.Espresso()
        self.assertEqual(drink.cost(), 40)

    def test_tea(self):
        drink = module.Tea()
        self.assertEqual(drink.cost(), 30)

    def test_milk_and_sugar(self):
        drink = module.Milk(module.Sugar(module.Espresso()))
        self.assertEqual(drink.cost(), 53)

    def test_caramel(self):
        drink = module.Caramel(module.Tea())
        self.assertEqual(drink.cost(), 38)

    def test_description(self):
        drink = module.Milk(module.Tea())
        self.assertEqual(drink.description(), "Чай, молоко")


if __name__ == "__main__":
    unittest.main()
