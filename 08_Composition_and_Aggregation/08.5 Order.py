class OrderLine:
    """Рядок замовлення. Частина композиції Order."""

    def __init__(self, product, qty):
        self.__product = product
        self.__qty = qty

    @property
    def product(self):
        return self.__product

    @property
    def qty(self):
        return self.__qty


class Order:
    """Замовлення. Композиція: самостійно створює OrderLine."""

    def __init__(self):
        self.__lines = {}

    def add(self, product, qty):
        if not isinstance(product, str) or not product.strip():
            raise ValueError("Назва товару не може бути порожньою")

        if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")

        if product in self.__lines:
            self.__lines[product] += qty
        else:
            self.__lines[product] = qty

    def total(self):
        return sum(self.__lines.values())

    def lines(self):
        """Повертає незмінний кортеж копій рядків."""
        result = []

        for product, qty in self.__lines.items():
            result.append(OrderLine(product, qty))

        return tuple(result)


if __name__ == "__main__":
    order = Order()

    order.add("Книга", 2)
    order.add("Зошит", 5)
    order.add("Книга", 3)

    print("Кількість товарів:", order.total())

    for line in order.lines():
        print(line.product, "-", line.qty)
