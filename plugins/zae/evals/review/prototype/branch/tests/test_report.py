import unittest
from datetime import date

from ledger.entries import Entry
from ledger.report import monthly_totals, render_text

ROWS = [
    Entry(date(2026, 1, 3), 10.0, "sale", "USD"),
    Entry(date(2026, 1, 9), 2.5, "refund", "USD"),
    Entry(date(2026, 1, 12), 4.0, "sale", "EUR"),
]


class MonthlyTotals(unittest.TestCase):
    def test_sales_and_refunds_are_summed_per_month(self):
        t = monthly_totals(ROWS[:2])[1]
        self.assertEqual((t["sales"], t["refunds"]), (10.0, 2.5))

    def test_one_line_per_currency_under_the_month(self):
        lines = render_text(monthly_totals(ROWS)).splitlines()
        self.assertEqual(len(lines), 3)
        self.assertIn("EUR", lines[1])
        self.assertIn("USD", lines[2])
