
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).parent / "13.3 PizzaBuilder.py"

spec = importlib.util.spec_from_file_location("pizza", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestPizzaBuilder(unittest.TestCase):
    """Перевіряє створення піци."""

    def test_create_pizza(self):
        pizza = (
            module.PizzaBuilder()
            .size("мала")
            .sauce("томатний")
            .topping("сир")
            .build()
        )

        self.assertEqual(pizza.size, "мала")
        self.assertEqual(pizza.toppings, ("сир",))

    def test_director(self):
        pizza = module.PizzaDirector.margherita()
        self.assertIn("помідори", pizza.toppings)

    def test_new_recipe(self):
        pizza = module.PizzaRecipes.vegetarian()
        self.assertIn("гриби", pizza.toppings)

    def test_missing_size(self):
        with self.assertRaises(ValueError):
            module.PizzaBuilder().sauce("томатний").build()

    def test_immutable_pizza(self):
        pizza = module.PizzaDirector.cheese()

        with self.assertRaises(AttributeError):
            pizza.size = "мала"


if __name__ == "__main__":
    unittest.main()
