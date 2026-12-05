class Printer:
    """Інтерфейс друку."""

    def print(self, text):
        raise NotImplementedError


class Scanner:
    """Інтерфейс сканування."""

    def scan(self):
        raise NotImplementedError


class FaxSender:
    """Інтерфейс надсилання факсу."""

    def fax(self, text):
        raise NotImplementedError


class OldPrinter(Printer):
    """Принтер, який уміє лише друкувати."""

    def print(self, text):
        return f"Друк: {text}"


class MultiFunction(Printer, Scanner, FaxSender):
    """Багатофункціональний пристрій."""

    def print(self, text):
        return f"Друк: {text}"

    def scan(self):
        return "Документ відскановано"

    def fax(self, text):
        return f"Факс надіслано: {text}"


def run_print_job(printer):
    """Виконує завдання друку."""
    return printer.print("Документ")


if __name__ == "__main__":
    old = OldPrinter()
    device = MultiFunction()

    print(run_print_job(old))
    print(device.scan())
    print(device.fax("Звіт"))
