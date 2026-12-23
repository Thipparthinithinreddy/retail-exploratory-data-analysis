import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from eda import money_spent, monthly_orders, orders_per_customer  # noqa: E402
from run_eda import demo_frame  # noqa: E402


class TestRetailEDA(unittest.TestCase):
    def setUp(self):
        self.df = demo_frame()

    def test_orders_count_distinct_invoices(self):
        orders = orders_per_customer(self.df)
        by_customer = dict(zip(orders["cust_id"], orders["num_orders"]))
        # Customer 101 has INV1 (two line items) + INV2 = 2 orders, not 3.
        self.assertEqual(by_customer[101], 2)
        self.assertEqual(by_customer[103], 3)

    def test_money_spent_sums_per_customer(self):
        spent = money_spent(self.df)
        by_customer = dict(zip(spent["cust_id"], spent["amount_spent"]))
        self.assertEqual(by_customer[101], 155.0)
        self.assertEqual(by_customer[103], 300.0)

    def test_monthly_orders_chronological(self):
        monthly = monthly_orders(self.df)
        self.assertEqual(list(monthly["num_orders"]), [1, 2, 2, 1])
        self.assertTrue(monthly["month"].is_monotonic_increasing)


if __name__ == "__main__":
    unittest.main()
