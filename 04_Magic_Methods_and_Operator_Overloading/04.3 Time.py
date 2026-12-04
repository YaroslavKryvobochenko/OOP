from functools import total_ordering


@total_ordering
class Time:
    """Час у годинах, хвилинах і секундах."""

    def __init__(self, hours=0, minutes=0, seconds=0):
        values = (hours, minutes, seconds)

        for value in values:
            if not isinstance(value, int) or isinstance(value, bool):
                raise ValueError("Час має складатися з цілих чисел")
            if value < 0:
                raise ValueError("Час не може бути від'ємним")

        self._total = hours * 3600 + minutes * 60 + seconds

    def __str__(self):
        hours = self._total // 3600
        minutes = (self._total % 3600) // 60
        seconds = self._total % 60

        return f"{hours:02}:{minutes:02}:{seconds:02}"

    def __repr__(self):
        return f"Time({self._total // 3600}, {(self._total % 3600) // 60}, {self._total % 60})"

    def __add__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return Time(0, 0, self._total + other._total)

    def __sub__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        result = self._total - other._total

        if result < 0:
            raise ValueError("Результат не може бути від'ємним")

        return Time(0, 0, result)

    def __eq__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return self._total < other._total

    def __hash__(self):
        return hash(self._total)


if __name__ == "__main__":
    a = Time(1, 30, 40)
    b = Time(0, 45, 30)

    print("a =", a)
    print("b =", b)
    print("a + b =", a + b)
    print("a - b =", a - b)
    print("a > b:", a > b)
    print("Хеш:", hash(a))
