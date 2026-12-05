from abc import ABC, abstractmethod


class Report(ABC):
    """Абстрактний шаблон звіту."""

    def build(self):
        """Створює повний звіт."""
        result = [self.header()]
        result.extend(self.rows())
        result.append(self.footer())

        return "\n".join(result)

    def header(self):
        """Повертає шапку звіту."""
        return "=== Звіт ==="

    @abstractmethod
    def rows(self):
        """Повертає рядки звіту."""
        pass

    def footer(self):
        """Повертає стандартний підвал."""
        return "=== Кінець звіту ==="


class SalesReport(Report):
    """Звіт про продажі товарів."""

    def __init__(self, sales):
        self.sales = sales

    def rows(self):
        result = []

        for product, amount in self.sales.items():
            result.append(f"{product}: {amount} грн")

        return result

    def footer(self):
        total = sum(self.sales.values())
        return f"Разом: {total} грн"


class InventoryReport(Report):
    """Звіт про залишки товарів."""

    def __init__(self, items):
        self.items = items

    def rows(self):
        result = []

        for product, quantity in self.items.items():
            result.append(f"{product}: {quantity} шт.")

        return result


if __name__ == "__main__":
    sales = SalesReport({
        "Книга": 200,
        "Зошит": 50
    })

    inventory = InventoryReport({
        "Книга": 10,
        "Зошит": 25
    })

    print(sales.build())
    print()
    print(inventory.build())
