
class InvalidTransition(Exception):
    """Помилка недозволеного переходу між станами."""


class NewState:
    """Нове замовлення."""

    def pay(self, order):
        order.state = PaidState()

    def cancel(self, order):
        order.state = CancelledState()


class PaidState:
    """Оплачене замовлення."""

    def ship(self, order):
        order.state = ShippedState()

    def cancel(self, order):
        order.state = CancelledState()


class ShippedState:
    """Відправлене замовлення."""

    def deliver(self, order):
        order.state = DeliveredState()


class DeliveredState:
    """Доставлене замовлення."""


class CancelledState:
    """Скасоване замовлення."""


class Order:
    """Замовлення з керуванням станами."""

    def __init__(self):
        self.state = NewState()

    def pay(self):
        """Оплачує замовлення."""
        if not isinstance(self.state, NewState):
            raise InvalidTransition("Неможливо оплатити замовлення")

        self.state.pay(self)

    def ship(self):
        """Відправляє замовлення."""
        if not isinstance(self.state, PaidState):
            raise InvalidTransition("Спочатку потрібно оплатити замовлення")

        self.state.ship(self)

    def deliver(self):
        """Позначає замовлення доставленим."""
        if not isinstance(self.state, ShippedState):
            raise InvalidTransition("Замовлення ще не відправлене")

        self.state.deliver(self)

    def cancel(self):
        """Скасовує замовлення."""
        if not isinstance(self.state, (NewState, PaidState)):
            raise InvalidTransition("Замовлення не можна скасувати")

        self.state.cancel(self)

    def status(self):
        """Повертає назву поточного стану."""
        return self.state.__class__.__name__


# Приклад роботи
order = Order()
print("Початковий стан:", order.status())

order.pay()
print("Після оплати:", order.status())

order.ship()
print("Після відправлення:", order.status())

order.deliver()
print("Після доставки:", order.status())
