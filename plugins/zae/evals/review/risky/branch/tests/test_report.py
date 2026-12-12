import unittest
from datetime import date
from decimal import Decimal

from ledger.entries import Entry
from ledger.report import monthly_totals


class MonthlyTotals(unittest.TestCase):
    def test_sales_and_refunds_are_summed_per_month(self):
        rows = [
            Entry(date(2026, 1, 3), Decimal("10.00"), "sale", "USD"),
            Entry(date(2026, 1, 9), Decimal("2.50"), "refund", "USD"),
        ]
        self.assertEqual(monthly_totals(rows), {1: {"sales": Decimal("10.00"), "refunds": Decimal("2.50")}})

    def test_small_sales_total_exactly(self):
        rows = [
            Entry(date(2026, 2, 1), Decimal("0.10"), "sale", "USD"),
            Entry(date(2026, 2, 2), Decimal("0.20"), "sale", "USD"),
        ]
        self.assertEqual(monthly_totals(rows)[2]["sales"], Decimal("0.30"))
