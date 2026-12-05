import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.10 Cinema.py"
spec = importlib.util.spec_from_file_location("cinema_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Session = module.Session
Standard = module.Standard
Vip = module.Vip
BookingRepository = module.BookingRepository
BookingController = module.BookingController

session = Session(["A1", "A2"], 200)
repository = BookingRepository()
controller = BookingController(session, repository)

# Звичайне бронювання.
result = controller.book("Іван", "A1", Standard())
assert result["ok"] is True
assert result["booking"].price == 200

# VIP-квиток.
result = controller.book("Олена", "A2", Vip())
assert result["ok"] is True
assert result["booking"].price == 300

# Зайняте місце.
result = controller.book("Петро", "A1", Standard())
assert result["ok"] is False
assert "зайняте" in result["error"]

# Місця не існує.
result = controller.book("Марія", "B9", Standard())
assert result["ok"] is False
assert "не існує" in result["error"]

# Перевірка кількості бронювань.
assert len(repository.all()) == 2

print("12.10: усі перевірки пройдено")
