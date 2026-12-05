import re
from datetime import date


class Stats:
    """High Cohesion: виконує статистичні обчислення."""

    @staticmethod
    def average(numbers):
        """Обчислює середнє значення."""
        if not numbers:
            return 0

        return sum(numbers) / len(numbers)

    @staticmethod
    def median(numbers):
        """Обчислює медіану."""
        if not numbers:
            return 0

        values = sorted(numbers)
        middle = len(values) // 2

        if len(values) % 2:
            return values[middle]

        return (values[middle - 1] + values[middle]) / 2


class TextTools:
    """High Cohesion: виконує операції з текстом."""

    @staticmethod
    def slugify(text):
        """Перетворює текст на простий URL-slug."""
        text = text.lower().strip()
        text = re.sub(r"\s+", "-", text)
        return re.sub(r"[^a-z0-9а-яіїєґ-]", "", text)

    @staticmethod
    def word_count(text):
        """Повертає кількість слів."""
        return len(text.split())


class Calendar:
    """High Cohesion: виконує календарні обчислення."""

    @staticmethod
    def is_leap(year):
        """Перевіряє, чи є рік високосним."""
        return (
            year % 400 == 0
            or (year % 4 == 0 and year % 100 != 0)
        )

    @staticmethod
    def days_in_month(year, month):
        """Повертає кількість днів у місяці."""
        if not 1 <= month <= 12:
            raise ValueError("Некоректний місяць")

        if month == 2:
            return 29 if Calendar.is_leap(year) else 28

        if month in (4, 6, 9, 11):
            return 30

        return 31


if __name__ == "__main__":
    print(Stats.average([10, 20, 30]))
    print(TextTools.slugify("Hello Python"))
    print(Calendar.days_in_month(2024, 2))
