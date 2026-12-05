class City:
    """Information Expert: зберігає назву міста."""

    def __init__(self, name):
        """Створює місто."""
        self.name = name


class Address:
    """Information Expert: зберігає місто адреси."""

    def __init__(self, city):
        """Створює адресу."""
        self.__city = city

    def city_name(self):
        """Повертає назву міста."""
        return self.__city.name


class Customer:
    """Low Coupling: приховує структуру адреси від інших класів."""

    def __init__(self, name, address):
        """Створює покупця."""
        self.name = name
        self.__address = address

    def city_name(self):
        """Делегує отримання міста адресі."""
        return self.__address.city_name()


class Shipping:
    """Low Coupling: працює лише з методом city_name()."""

    def cost(self, customer):
        """Розраховує доставку залежно від міста."""
        if customer.city_name() == "Київ":
            return 50

        return 100


if __name__ == "__main__":
    city = City("Київ")
    address = Address(city)
    customer = Customer("Іван", address)

    shipping = Shipping()

    print(shipping.cost(customer))
