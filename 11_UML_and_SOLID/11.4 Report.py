class ReportData:
    """Зберігає дані та обчислює статистику."""

    def __init__(self, numbers):
        self.numbers = numbers

    def total(self):
        """Повертає суму чисел."""
        return sum(self.numbers)

    def average(self):
        """Повертає середнє значення."""
        if not self.numbers:
            return 0

        return self.total() / len(self.numbers)


class TextFormatter:
    """Форматує статистику у звичайний текст."""

    def format(self, data):
        """Створює текстовий звіт."""
        return (
            f"Сума: {data.total()}\n"
            f"Середнє: {data.average()}"
        )


class CsvFormatter:
    """Форматує статистику у CSV."""

    def format(self, data):
        """Створює CSV-звіт."""
        return (
            "total,average\n"
            f"{data.total()},{data.average()}"
        )


class Saver:
    """Інтерфейс для збереження звіту."""

    def save(self, text):
        raise NotImplementedError


class MemorySaver(Saver):
    """Зберігає звіт у пам'яті."""

    def __init__(self):
        self.saved = []

    def save(self, text):
        self.saved.append(text)


def create_report(numbers, formatter, saver):
    """Створює та зберігає звіт."""
    data = ReportData(numbers)
    text = formatter.format(data)
    saver.save(text)

    return text


if __name__ == "__main__":
    saver = MemorySaver()

    report = create_report(
        [10, 20, 30],
        TextFormatter(),
        saver
    )

    print(report)
