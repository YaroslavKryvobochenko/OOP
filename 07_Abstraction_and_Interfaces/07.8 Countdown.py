from collections.abc import Sequence


class Countdown(Sequence):
    """Послідовність чисел від n до 1."""

    def __init__(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("n має бути невід'ємним цілим числом")

        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, index):
        numbers = range(self.n, 0, -1)
        return numbers[index]


if __name__ == "__main__":
    countdown = Countdown(5)

    print(list(countdown))
    print(3 in countdown)
    print(countdown.index(4))
    print(countdown.count(2))
