import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.5 Discount.py"

spec = importlib.util.spec_from_file_location("discount_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

price = module.price
RegularDiscount = module.RegularDiscount
VipDiscount = module.VipDiscount
StudentDiscount = module.StudentDiscount
EmployeeDiscount = module.EmployeeDiscount


class TestDiscount(unittest.TestCase):

    def test_regular_discount(self):
        self.assertEqual(price(1000, RegularDiscount()), 950)

    def test_vip_discount(self):
        self.assertEqual(price(1000, VipDiscount()), 800)

    def test_student_discount(self):
        self.assertEqual(price(1000, StudentDiscount()), 900)

    def test_employee_discount(self):
        self.assertEqual(price(1000, EmployeeDiscount()), 700)

    def test_zero_amount(self):
        self.assertEqual(price(0, VipDiscount()), 0)

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            price(-100, RegularDiscount())


if __name__ == "__main__":
    unittest.main()
