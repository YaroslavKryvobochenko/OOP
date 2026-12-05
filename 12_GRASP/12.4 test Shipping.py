import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.4 Shipping.py"
spec = importlib.util.spec_from_file_location("shipping_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

City = module.City
Address = module.Address
Customer = module.Customer
Shipping = module.Shipping

shipping = Shipping()

customer = Customer("Іван", Address(City("Київ")))
assert shipping.cost(customer) == 50

customer = Customer("Олена", Address(City("Львів")))
assert shipping.cost(customer) == 100

class FakeCustomer:
    """Підставний покупець для перевірки Shipping."""

    def city_name(self):
        return "Київ"

assert shipping.cost(FakeCustomer()) == 50

print("12.4: усі перевірки пройдено")
