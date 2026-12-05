import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.4 Report.py"

spec = importlib.util.spec_from_file_location("report_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

ReportData = module.ReportData
TextFormatter = module.TextFormatter
CsvFormatter = module.CsvFormatter
MemorySaver = module.MemorySaver
create_report = module.create_report


class TestReport(unittest.TestCase):

    def test_total(self):
        data = ReportData([10, 20, 30])
        self.assertEqual(data.total(), 60)

    def test_average(self):
        data = ReportData([10, 20, 30])
        self.assertEqual(data.average(), 20)

    def test_empty_average(self):
        data = ReportData([])
        self.assertEqual(data.average(), 0)

    def test_text_formatter(self):
        data = ReportData([10, 20])
        text = TextFormatter().format(data)

        self.assertIn("Сума: 30", text)

    def test_csv_formatter(self):
        data = ReportData([10, 20])
        text = CsvFormatter().format(data)

        self.assertIn("30,15.0", text)

    def test_memory_saver(self):
        saver = MemorySaver()

        create_report([5, 5], TextFormatter(), saver)

        self.assertEqual(len(saver.saved), 1)


if __name__ == "__main__":
    unittest.main()
