import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.7 Machine.py"

spec = importlib.util.spec_from_file_location("machine_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

OldPrinter = module.OldPrinter
MultiFunction = module.MultiFunction
run_print_job = module.run_print_job


class TestMachine(unittest.TestCase):

    def test_old_printer(self):
        printer = OldPrinter()

        self.assertEqual(
            printer.print("Текст"),
            "Друк: Текст"
        )

    def test_multifunction_print(self):
        device = MultiFunction()

        self.assertEqual(
            device.print("Текст"),
            "Друк: Текст"
        )

    def test_multifunction_scan(self):
        device = MultiFunction()

        self.assertEqual(
            device.scan(),
            "Документ відскановано"
        )

    def test_multifunction_fax(self):
        device = MultiFunction()

        self.assertEqual(
            device.fax("Звіт"),
            "Факс надіслано: Звіт"
        )

    def test_run_print_job(self):
        self.assertEqual(
            run_print_job(OldPrinter()),
            "Друк: Документ"
        )


if __name__ == "__main__":
    unittest.main()
