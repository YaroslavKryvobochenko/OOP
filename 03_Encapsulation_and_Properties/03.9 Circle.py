import math


class Circle:
    """Клас для роботи з колом."""

    def __init__(self, radius):
        """Створює коло."""
        self._area_cache = None
        self._compute_count = 0
        self.radius = radius

    @property
    def radius(self):
        """Повертає радіус."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Перевіряє та встановлює радіус."""
        if value <= 0:
            raise ValueError("Радіус повинен бути додатним")

        self._radius = value
        self._area_cache = None

    @property
    def area(self):
        """Повертає площу кола з кешу або обчислює її."""
        if self._area_cache is None:
            self._area_cache = math.pi * self._radius ** 2
            self._compute_count += 1

        return self._area_cache

    @property
    def compute_count(self):
        """Повертає кількість обчислень площі."""
        return self._compute_count


if __name__ == "__main__":
    коло1 = Circle(5)
    коло2 = Circle(3)

    print("Площа першого:", коло1.area)
    print("Площа першого ще раз:", коло1.area)

    коло1.radius = 10

    print("Нова площа:", коло1.area)
    print("Кількість обчислень:", коло1.compute_count)

    print("Площа другого:", коло2.area)
