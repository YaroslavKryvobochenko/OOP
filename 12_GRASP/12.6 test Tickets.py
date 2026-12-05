import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.6 Tickets.py"
spec = importlib.util.spec_from_file_location("tickets_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Adult = module.Adult
Child = module.Child
Senior = module.Senior
Group = module.Group
total = module.total

assert total([Adult()], 100) == 100
assert total([Child()], 100) == 50
assert total([Senior()], 100) == 70

assert total([Adult(), Child(), Senior()], 100) == 220
assert total([Group(3)], 100) == 270

try:
    Group(0)
    assert False
except ValueError:
    assert True

print("12.6: усі перевірки пройдено")
