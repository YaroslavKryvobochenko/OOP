import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "05.1 Animal.py"

специфікація = importlib.util.spec_from_file_location(
    "animal_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Animal = модуль.Animal
Dog = модуль.Dog
Cat = модуль.Cat
Cow = модуль.Cow


class TestAnimal(unittest.TestCase):
    def test_dog_speak(self):
        dog = Dog("Бобік")
        self.assertEqual(dog.speak(), "Гав!")

    def test_cat_intro(self):
        cat = Cat("Мурчик")
        self.assertEqual(cat.intro(), "Я Мурчик. Няв!")

    def test_cow_speak(self):
        cow = Cow("Зірка")
        self.assertEqual(cow.speak(), "Му!")

    def test_inheritance(self):
        dog = Dog("Бобік")
        self.assertIsInstance(dog, Animal)


if __name__ == "__main__":
    unittest.main()
