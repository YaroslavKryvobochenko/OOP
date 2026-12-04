import hashlib


class Password:
    """Клас для безпечного зберігання пароля."""

    def __init__(self, password):
        """Створює пароль."""
        self._password_hash = ""
        self.set(password)

    def set(self, new):
        """Зберігає хеш нового пароля."""
        if len(new) < 8:
            raise ValueError("Пароль повинен мати мінімум 8 символів")

        self._password_hash = hashlib.sha256(
            new.encode()
        ).hexdigest()

    def check(self, candidate):
        """Перевіряє пароль."""
        candidate_hash = hashlib.sha256(
            candidate.encode()
        ).hexdigest()

        return self._password_hash == candidate_hash


if __name__ == "__main__":
    пароль1 = Password("password123")
    пароль2 = Password("hello12345")

    print(пароль1.check("password123"))
    print(пароль1.check("wrongpass"))
    print(пароль2.check("hello12345"))
