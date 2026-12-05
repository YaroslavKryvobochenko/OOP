from contextlib import contextmanager


class ResourceError(Exception):
    """Базовий виняток для помилок роботи з ресурсами."""


class Resource:
    """Ресурс із ручним менеджером контексту."""

    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.opened = False

    def __enter__(self):
        """Відкриває ресурс і повертає його."""
        self.opened = True
        self.log.append(f"open: {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Закриває ресурс незалежно від наявності помилки."""
        self.opened = False
        self.log.append(f"close: {self.name}")

        return False


@contextmanager
def opened(name, log):
    """Відкриває ресурс і гарантовано записує його закриття."""
    log.append(f"open: {name}")

    try:
        yield name
    finally:
        log.append(f"close: {name}")


if __name__ == "__main__":
    log = []

    with Resource("перший", log):
        with Resource("другий", log):
            print("Ресурси використовуються")

    print(log)

    log = []

    with opened("файл", log) as resource:
        print("Відкрито:", resource)

    print(log)
