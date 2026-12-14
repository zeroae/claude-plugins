import os
import tempfile
import unittest
from datetime import date

from ledger.entries import Entry
from ledger.report import monthly_totals, only_month, write_csv

ROWS = [
    Entry(date(2025, 1, 3), 10.0, "sale", "USD"),
    Entry(date(2026, 1, 9), 2.5, "refund", "USD"),
    Entry(date(2026, 1, 12), 40.0, "sale", "USD"),
]


class MonthlyTotals(unittest.TestCase):
    def test_each_month_of_each_year_has_its_own_total(self):
        self.assertEqual(
            monthly_totals(ROWS),
            {"2025-01": {"sales": 10.0, "refunds": 0.0}, "2026-01": {"sales": 40.0, "refunds": 2.5}},
        )

    def test_one_month_is_picked(self):
        self.assertEqual(list(only_month(monthly_totals(ROWS), "2026-01")), ["2026-01"])

    def test_a_month_with_no_entries_gives_nothing(self):
        self.assertEqual(only_month(monthly_totals(ROWS), "2024-07"), {})

    def test_the_csv_file_is_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out.csv")
            write_csv(monthly_totals(ROWS), path)
            self.assertTrue(os.path.exists(path))
