class Product:
    """Клас для роботи з товаром."""

    def __init__(self, name, price, discount=0):
        self.name = name
        self.price = price
        self.discount = 0
        self.set_discount(discount)

    def final_price(self):
        """Обчислює ціну зі знижкою."""
        return self.price * (1 - self.discount / 100)

    def set_discount(self, p):
        """Встановлює знижку."""
        if p < 0 or p > 100:
            raise ValueError("Знижка повинна бути від 0 до 100")

        self.discount = p

    def total(self, qty):
        """Обчислює загальну вартість."""
        return self.final_price() * qty


if __name__ == "__main__":
    товар = Product("Телефон", 1000, 10)

    print("Ціна зі знижкою:", товар.final_price())
    print("Вартість трьох товарів:", товар.total(3))
