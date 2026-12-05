class ConfigError(Exception):
    """Помилка завантаження конфігурації."""

    def __init__(self, message):
        self.message = message
        super().__init__(message)


def load_port(config):
    """Завантажує та перевіряє номер порту."""
    try:
        port = int(config["port"])
    except (KeyError, ValueError) as error:
        raise ConfigError("Некоректне значення порту") from error

    if port < 1 or port > 65535:
        raise ConfigError("Порт має бути в межах від 1 до 65535")

    return port


if __name__ == "__main__":
    config = {"port": "8080"}

    try:
        print("Порт:", load_port(config))
        print("Порт:", load_port({"port": "abc"}))
    except ConfigError as error:
        print("Помилка конфігурації:", error)

        if error.__cause__:
            print("Початкова помилка:", error.__cause__)
