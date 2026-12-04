class Email:
    """Клас для роботи з електронною поштою."""

    def __init__(self, address):
        """Створює електронну адресу."""
        self.address = address

    @property
    def address(self):
        """Повертає електронну адресу."""
        return self._address

    @address.setter
    def address(self, value):
        """Перевіряє та встановлює адресу."""
        if not isinstance(value, str) or value.count("@") != 1:
            raise ValueError("Некоректна електронна адреса")

        user, domain = value.split("@")

        if not user or not domain:
            raise ValueError("Адреса має містити ім'я та домен")

        if "." not in domain:
            raise ValueError("Домен повинен містити крапку")

        if domain.startswith(".") or domain.endswith("."):
            raise ValueError("Некоректний домен")

        self._address = value
        self._user = user
        self._domain = domain

    @property
    def user(self):
        """Повертає ім'я користувача."""
        return self._user

    @property
    def domain(self):
        """Повертає домен."""
        return self._domain


if __name__ == "__main__":
    пошта1 = Email("ivan@gmail.com")
    пошта2 = Email("olena@ukr.net")

    print("Адреса:", пошта1.address)
    print("Користувач:", пошта1.user)
    print("Домен:", пошта1.domain)

    print("Друга адреса:", пошта2.address)
