from itertools import islice
from collections import deque


def chunks(seq, n):
    """Повертає послідовність частинами по n елементів."""
    if n <= 0:
        raise ValueError("Розмір частини має бути додатним")

    iterator = iter(seq)

    while True:
        part = list(islice(iterator, n))

        if not part:
            break

        yield part


def windows(seq, k):
    """Повертає послідовні вікна довжиною k."""
    if k <= 0:
        raise ValueError("Розмір вікна має бути додатним")

    window = deque(maxlen=k)

    for item in seq:
        window.append(item)

        if len(window) == k:
            yield tuple(window)


def take(iterable, n):
    """Повертає перші n елементів."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    yield from islice(iterable, n)


def primes():
    """Нескінченно генерує прості числа."""
    number = 2
    found = []

    while True:
        is_prime = True

        for prime in found:
            if prime * prime > number:
                break

            if number % prime == 0:
                is_prime = False
                break

        if is_prime:
            found.append(number)
            yield number

        number += 1


if __name__ == "__main__":
    print("Частини:", list(chunks([1, 2, 3, 4, 5], 2)))
    print("Вікна:", list(windows([1, 2, 3, 4], 2)))
    print("Перші числа:", list(take(range(10), 3)))
    print("Прості:", list(take(primes(), 10)))
