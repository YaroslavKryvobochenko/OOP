class Invoice:
    """Information Expert: зберігає дані власного рахунку."""

    def __init__(self, number, amount):
        """Створює рахунок."""
        if amount < 0:
            raise ValueError("Сума не може бути від'ємною")

        self.number = number
        self.amount = amount


class InvoiceRepository:
    """Pure Fabrication: окремо відповідає за зберігання рахунків."""

    def __init__(self):
        """Створює порожнє сховище."""
        self.__invoices = {}

    def save(self, invoice):
        """Зберігає рахунок або замінює попередній."""
        self.__invoices[invoice.number] = invoice

    def find(self, number):
        """Шукає рахунок за номером."""
        return self.__invoices.get(number)

    def total_amount(self):
        """Рахує суму всіх збережених рахунків."""
        return sum(
            invoice.amount
            for invoice in self.__invoices.values()
        )


if __name__ == "__main__":
    repository = InvoiceRepository()

    repository.save(Invoice("A1", 100))
    repository.save(Invoice("A2", 200))

    print(repository.find("A1").amount)
    print(repository.total_amount())
