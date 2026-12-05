import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.7 Invoice.py"
spec = importlib.util.spec_from_file_location("invoice_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Invoice = module.Invoice
InvoiceRepository = module.InvoiceRepository

repository = InvoiceRepository()

invoice = Invoice("A1", 100)
repository.save(invoice)
assert repository.find("A1") is invoice

assert repository.find("UNKNOWN") is None

repository.save(Invoice("A2", 200))
assert repository.total_amount() == 300

repository.save(Invoice("A1", 150))
assert repository.total_amount() == 350

print("12.7: усі перевірки пройдено")
