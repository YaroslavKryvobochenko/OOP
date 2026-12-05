import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.9 Money.py"
spec = importlib.util.spec_from_file_location("money_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Money = module.Money
FixedRates = module.FixedRates
CachedRates = module.CachedRates

rates = FixedRates({
    ("UAH", "USD"): 0.025,
    ("USD", "UAH"): 40
})

money = Money(4000, "UAH")
result = money.convert("USD", rates)
assert result.amount == 100
assert result.currency == "USD"

cached = CachedRates(rates)
money.convert("USD", cached)
money.convert("USD", cached)
assert cached.calls == 1

same_currency = Money(100, "UAH").convert("UAH", cached)
assert same_currency.amount == 100

try:
    money.convert("EUR", rates)
    assert False
except ValueError:
    assert True

print("12.9: усі перевірки пройдено")
