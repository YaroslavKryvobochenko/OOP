import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.7 Duck.py"

специфікація = importlib.util.spec_from_file_location(
    "duck_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Duck = модуль.Duck
Flyer = модуль.Flyer
Swimmer = модуль.Swimmer
Walker = модуль.Walker


class TestDuck(unittest.TestCase):
    def test_all_movements(self):
        duck = Duck()
        self.assertEqual(
            duck.move(),
            ["ходить", "плаває", "літає"]
        )

    def test_mro_order(self):
        names = [cls.__name__ for cls in Duck.mro()]

        self.assertEqual(
            names[:4],
            ["Duck", "Flyer", "Swimmer", "Walker"]
        )

    def test_is_flyer(self):
        duck = Duck()
        self.assertIsInstance(duck, Flyer)

    def test_is_swimmer(self):
        duck = Duck()
        self.assertIsInstance(duck, Swimmer)

    def test_is_walker(self):
        duck = Duck()
        self.assertIsInstance(duck, Walker)


if __name__ == "__main__":
    unittest.main()
