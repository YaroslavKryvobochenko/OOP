class RetryBaseError(Exception):
    """Базовий виняток для помилок повторного виконання."""


class RetryError(RetryBaseError):
    """Виняток після вичерпання всіх спроб."""

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"Не вдалося виконати операцію: {len(errors)} помилок")


def retry(fn, attempts, exceptions):
    """Повторює fn до успіху або вичерпання кількості спроб."""
    if attempts <= 0:
        raise ValueError("Кількість спроб має бути додатною")

    errors = []

    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)

    raise RetryError(errors)


if __name__ == "__main__":
    count = 0

    def unstable():
        """Перші два виклики завершуються помилкою."""
        global count
        count += 1

        if count < 3:
            raise ValueError("Тимчасова помилка")

        return "Успіх"

    try:
        print(retry(unstable, 3, (ValueError,)))
    except RetryError as error:
        print(error)
        print(error.errors)
