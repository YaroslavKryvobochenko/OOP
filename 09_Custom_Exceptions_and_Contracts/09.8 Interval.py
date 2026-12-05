class IntervalBaseError(Exception):
    """Базовий виняток для помилок інтервалу."""


class InvariantError(IntervalBaseError):
    """Виняток при порушенні інваріанта інтервалу."""

    def __init__(self, lo, hi):
        self.lo = lo
        self.hi = hi
        super().__init__(f"Некоректний інтервал: {lo} > {hi}")


class Interval:
    """Інтервал із інваріантом lo <= hi."""

    def __init__(self, lo, hi):
        if lo > hi:
            raise InvariantError(lo, hi)

        self.__lo = lo
        self.__hi = hi

    @property
    def lo(self):
        return self.__lo

    @property
    def hi(self):
        return self.__hi

    def shift(self, d):
        """Переміщує обидві межі на d."""
        new_lo = self.__lo + d
        new_hi = self.__hi + d

        if new_lo > new_hi:
            raise InvariantError(new_lo, new_hi)

        self.__lo = new_lo
        self.__hi = new_hi

    def widen(self, k):
        """Розширює інтервал на k з кожного боку."""
        if k < 0:
            raise ValueError("Ширина має бути невід'ємною")

        new_lo = self.__lo - k
        new_hi = self.__hi + k

        if new_lo > new_hi:
            raise InvariantError(new_lo, new_hi)

        self.__lo = new_lo
        self.__hi = new_hi

    def set_lo(self, x):
        """Змінює нижню межу інтервалу."""
        if x > self.__hi:
            raise InvariantError(x, self.__hi)

        self.__lo = x


if __name__ == "__main__":
    interval = Interval(2, 8)

    interval.shift(3)
    print("Після зсуву:", interval.lo, interval.hi)

    interval.widen(2)
    print("Після розширення:", interval.lo, interval.hi)

    interval.set_lo(0)
    print("Нова нижня межа:", interval.lo)
