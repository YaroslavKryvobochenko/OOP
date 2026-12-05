import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.5 Tools.py"
spec = importlib.util.spec_from_file_location("tools_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Stats = module.Stats
TextTools = module.TextTools
Calendar = module.Calendar

assert Stats.average([10, 20, 30]) == 20
assert Stats.median([1, 3, 5]) == 3
assert Stats.median([]) == 0

assert TextTools.slugify("Hello Python") == "hello-python"
assert TextTools.word_count("Привіт світ") == 2

assert Calendar.is_leap(2024) is True
assert Calendar.is_leap(2023) is False
assert Calendar.days_in_month(2024, 2) == 29

print("12.5: усі перевірки пройдено")
