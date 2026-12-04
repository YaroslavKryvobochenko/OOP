class Date:
    """Клас для роботи з датами."""

    def __init__(self, year, month, day):
        """Створює дату."""
        if year < 1 or month < 1 or month > 12:
            raise ValueError("Некоректна дата")

        if day < 1 or day > self.days_in_month():
            raise ValueError("Некоректний день")

        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        """Створює дату з тексту."""
        parts = date_string.split("-")

        if len(parts) != 3:
            raise ValueError("Неправильний формат дати")

        year = int(parts[0])
        month = int(parts[1])
        day = int(parts[2])

        return cls(year, month, day)

    @staticmethod
    def is_leap(year):
        """Перевіряє, чи є рік високосним."""
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    def days_in_month(self):
        """Повертає кількість днів у місяці."""
        days = [31, 28, 31, 30, 31, 30,
                31, 31, 30, 31, 30, 31]

        if self.month == 2 and Date.is_leap(self.year):
            return 29

        return days[self.month - 1]


if __name__ == "__main__":
    дата1 = Date(2024, 2, 10)
    дата2 = Date.from_string("2023-05-15")
    дата3 = Date.from_string("2024-12-01")

    print(дата1.days_in_month())
    print(дата2.days_in_month())
    print(дата3.days_in_month())
    print("2024 високосний:", Date.is_leap(2024))
