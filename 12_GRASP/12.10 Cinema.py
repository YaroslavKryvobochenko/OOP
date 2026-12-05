from abc import ABC, abstractmethod


# Відповідальність                 Клас                  Принцип GRASP
# Зберігає місця та ціну           Session               Information Expert
# Рахує вартість                   PriceRule             Polymorphism
# Представляє бронювання           Booking               Information Expert
# Зберігає бронювання              BookingRepository     Pure Fabrication
# Координує бронювання             BookingController     Controller
# Вибирає правило ціни             BookingController     Indirection


class PriceRule(ABC):
    """Polymorphism: кожне правило самостійно визначає ціну."""

    @abstractmethod
    def calculate(self, base_price):
        """Розраховує ціну квитка."""
        pass


class Standard(PriceRule):
    """Polymorphism: стандартний квиток має повну ціну."""

    def calculate(self, base_price):
        """Повертає повну ціну."""
        return base_price


class Vip(PriceRule):
    """Polymorphism: VIP-квиток має націнку 50%."""

    def calculate(self, base_price):
        """Повертає VIP-ціну."""
        return base_price * 1.5


class Session:
    """Information Expert: знає місця та базову ціну сеансу."""

    def __init__(self, seats, price):
        """Створює сеанс із доступними місцями."""
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.__seats = set(seats)
        self.__occupied = set()
        self.price = price

    def reserve(self, seat):
        """Бронює місце, якщо воно існує та вільне."""
        if seat not in self.__seats:
            raise ValueError("Такого місця не існує")

        if seat in self.__occupied:
            raise ValueError("Місце вже зайняте")

        self.__occupied.add(seat)

    def available(self, seat):
        """Перевіряє, чи вільне місце."""
        return seat in self.__seats and seat not in self.__occupied


class Booking:
    """Information Expert: зберігає дані конкретного бронювання."""

    def __init__(self, customer, seat, price):
        """Створює бронювання."""
        self.customer = customer
        self.seat = seat
        self.price = price


class BookingRepository:
    """Pure Fabrication: окремо зберігає бронювання."""

    def __init__(self):
        """Створює порожнє сховище."""
        self.__bookings = []

    def save(self, booking):
        """Зберігає бронювання."""
        self.__bookings.append(booking)

    def all(self):
        """Повертає кортеж бронювань."""
        return tuple(self.__bookings)


class BookingController:
    """Controller: координує бронювання та обробляє помилки."""

    def __init__(self, session, repository):
        """Отримує сеанс і сховище."""
        self.session = session
        self.repository = repository

    def book(self, customer, seat, rule):
        """Бронює місце та повертає результат операції."""
        try:
            if not isinstance(rule, PriceRule):
                raise TypeError("Невідоме правило ціни")

            price = rule.calculate(self.session.price)
            self.session.reserve(seat)

            booking = Booking(customer, seat, price)
            self.repository.save(booking)

            return {
                "ok": True,
                "booking": booking
            }

        except (ValueError, TypeError) as error:
            return {
                "ok": False,
                "error": str(error)
            }


if __name__ == "__main__":
    session = Session(["A1", "A2", "A3"], 200)
    repository = BookingRepository()
    controller = BookingController(session, repository)

    result = controller.book("Іван", "A1", Standard())

    print(result)
