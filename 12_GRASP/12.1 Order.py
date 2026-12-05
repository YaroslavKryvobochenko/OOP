class Product:
    """Information Expert: зберігає власні дані про товар."""

    def __init__(self, name, price):
        """Створює товар."""
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.name = name
        self.price = price


class OrderLine:
    """Information Expert: знає товар і кількість для розрахунку позиції."""

    def __init__(self, product, qty):
        """Створює позицію замовлення."""
        if qty <= 0:
            raise ValueError("Кількість має бути більшою за нуль")

        self.__product = product
        self.__qty = qty

    def subtotal(self):
        """Рахує вартість позиції."""
        return self.__product.price * self.__qty


class Order:
    """Information Expert: знає свої позиції та знижку для розрахунку суми."""

    def __init__(self, discount_pct=0):
        """Створює замовлення."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("Некоректна знижка")

        self.__discount_pct = discount_pct
        self.__lines = []

    def add(self, product, qty):
        """Додає товар до замовлення."""
        self.__lines.append(OrderLine(product, qty))

    def total(self):
        """Рахує загальну суму зі знижкою."""
        subtotal = sum(line.subtotal() for line in self.__lines)
        return subtotal * (1 - self.__discount_pct / 100)


if __name__ == "__main__":
    product = Product("Книга", 200)
    order = Order(10)

    order.add(product, 2)

    print(order.total())
