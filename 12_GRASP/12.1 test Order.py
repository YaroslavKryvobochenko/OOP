import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.1 Order.py"
spec = importlib.util.spec_from_file_location("order_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Product = module.Product
Order = module.Order

product = Product("Книга", 200)

order = Order()
order.add(product, 2)
assert order.total() == 400

discount_order = Order(10)
discount_order.add(product, 2)
assert discount_order.total() == 360

empty_order = Order()
assert empty_order.total() == 0

print("12.1: усі перевірки пройдено")
