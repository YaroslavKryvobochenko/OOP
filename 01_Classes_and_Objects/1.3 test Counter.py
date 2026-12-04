"""Тести до задачі 1.3."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас Counter
шлях = Path(__file__).parent / "1.3 Counter.py"

специфікація = importlib.util.spec_from_file_location(
    "counter_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Counter = модуль.Counter


class TestCounter(unittest.TestCase):
    """Тести класу Counter."""

    def test_initial_value(self):
        """Перевірка початкового значення."""
        лічильник = Counter()

        self.assertEqual(лічильник.value(), 0)

    def test_increment(self):
        """Перевірка збільшення."""
        лічильник = Counter()
        лічильник.increment()
        лічильник.increment()

        self.assertEqual(лічильник.value(), 2)

    def test_decrement(self):
        """Перевірка зменшення."""
        лічильник = Counter()
        лічильник.increment()
        лічильник.decrement()

        self.assertEqual(лічильник.value(), 0)

    def test_not_below_zero(self):
        """Перевірка, що значення не стає від'ємним."""
        лічильник = Counter()
        лічильник.decrement()

        self.assertEqual(лічильник.value(), 0)

    def test_reset(self):
        """Перевірка скидання."""
        лічильник = Counter()
        лічильник.increment()
        лічильник.reset()

        self.assertEqual(лічильник.value(), 0)


if __name__ == "__main__":
    unittest.main()
