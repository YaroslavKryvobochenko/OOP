import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.5 Drawable.py"

специфікація = importlib.util.spec_from_file_location(
    "drawable_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Circle = модуль.Circle
Label = модуль.Label
Person = модуль.Person
render_all = модуль.render_all


class TestDrawable(unittest.TestCase):

    def test_circle(self):
        circle = Circle(5)

        self.assertEqual(
            circle.draw(),
            "Малюємо коло радіусом 5"
        )

    def test_label(self):
        label = Label("Привіт")

        self.assertEqual(
            label.draw(),
            "Малюємо текст: Привіт"
        )

    def test_render_all(self):
        objects = [
            Circle(3),
            Person("Іван"),
            Label("Тест")
        ]

        result = render_all(objects)

        self.assertEqual(len(result), 2)

    def test_empty_list(self):
        self.assertEqual(render_all([]), [])


if __name__ == "__main__":
    unittest.main()
