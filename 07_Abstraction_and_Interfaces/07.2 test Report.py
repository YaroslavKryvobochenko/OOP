import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.2 Report.py"

специфікація = importlib.util.spec_from_file_location(
    "report_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Report = модуль.Report
SalesReport = модуль.SalesReport
InventoryReport = модуль.InventoryReport


class TestReport(unittest.TestCase):

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Report()

    def test_sales_total(self):
        report = SalesReport({
            "Книга": 200,
            "Зошит": 50
        })

        self.assertIn("Разом: 250 грн", report.build())

    def test_inventory_rows(self):
        report = InventoryReport({
            "Книга": 10
        })

        result = report.build()

        self.assertIn("Книга: 10 шт.", result)
        self.assertIn("Кінець звіту", result)

    def test_empty_sales(self):
        report = SalesReport({})

        self.assertIn("Разом: 0 грн", report.build())


if __name__ == "__main__":
    unittest.main()
