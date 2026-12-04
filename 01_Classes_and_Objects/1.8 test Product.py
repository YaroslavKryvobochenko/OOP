"""Тести до задачі 1.8."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Product
шлях = Path(__file__).parent / "1.8 Product.py"

специфікація = importlib.util.spec_from_file_location(
    "product_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Product = модуль.Product


class TestProduct(unittest.TestCase):
    """Тести класу Product."""

    def test_final_price(self):
        """Перевірка ціни зі знижкою."""
        товар = Product("Телефон", 1000, 10)

        self.assertEqual(товар.final_price(), 900)

    def test_set_discount(self):
        """Перевірка зміни знижки."""
        товар = Product("Телефон", 1000)
        товар.set_discount(20)

        self.assertEqual(товар.final_price(), 800)

    def test_total(self):
        """Перевірка загальної вартості."""
        товар = Product("Телефон", 100)

        self.assertEqual(товар.total(3), 300)

    def test_invalid_discount(self):
        """Перевірка некоректної знижки."""
        товар = Product("Телефон", 1000)

        with self.assertRaises(ValueError):
            товар.set_discount(120)


if __name__ == "__main__":
    unittest.main()
