"""Тести до задачі 1.6."""

import unittest
import importlib.util
from pathlib import Path


# Завантажуємо клас LightSwitch
шлях = Path(__file__).parent / "1.6 LightSwitch.py"

специфікація = importlib.util.spec_from_file_location(
    "light_switch_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

LightSwitch = модуль.LightSwitch


class TestLightSwitch(unittest.TestCase):
    """Тести класу LightSwitch."""

    def test_initial_state(self):
        """Перевірка початкового стану."""
        вимикач = LightSwitch()

        self.assertFalse(вимикач.is_on())

    def test_turn_on(self):
        """Перевірка увімкнення світла."""
        вимикач = LightSwitch()
        вимикач.toggle()

        self.assertTrue(вимикач.is_on())

    def test_turn_off(self):
        """Перевірка вимкнення світла."""
        вимикач = LightSwitch()
        вимикач.toggle()
        вимикач.toggle()

        self.assertFalse(вимикач.is_on())

    def test_switches_count(self):
        """Перевірка кількості перемикань."""
        вимикач = LightSwitch()
        вимикач.toggle()
        вимикач.toggle()

        self.assertEqual(вимикач.switches(), 2)


if __name__ == "__main__":
    unittest.main()
