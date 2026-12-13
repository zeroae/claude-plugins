import json
import os
import tempfile
import unittest
from datetime import date

from ledger import config
from ledger.entries import Entry
from ledger.report import monthly_totals, render_json, render_text

ROWS = [
    Entry(date(2026, 1, 3), 10.0, "sale", "USD"),
    Entry(date(2026, 1, 9), 2.5, "refund", "USD"),
    Entry(date(2026, 1, 12), 4.0, "sale", "EUR"),
]


class MonthlyTotals(unittest.TestCase):
    def test_sales_and_refunds_are_summed_per_month(self):
        t = monthly_totals(ROWS[:2])[1]
        self.assertEqual((t["sales"], t["refunds"]), (10.0, 2.5))

    def test_each_month_is_broken_down_by_currency(self):
        t = monthly_totals(ROWS)[1]
        self.assertEqual(
            t["by_currency"],
            {"USD": {"sales": 10.0, "refunds": 2.5}, "EUR": {"sales": 4.0, "refunds": 0.0}},
        )

    def test_text_shows_one_line_per_currency_under_the_month(self):
        lines = render_text(monthly_totals(ROWS)).splitlines()
        self.assertEqual(len(lines), 3)
        self.assertIn("EUR", lines[1])

    def test_json_names_the_account_currency_and_the_breakdown(self):
        month = json.loads(render_json(monthly_totals(ROWS, "EUR")))["1"]
        self.assertEqual(month["currency"], "EUR")
        self.assertEqual(month["by_currency"]["EUR"], {"sales": 4.0, "refunds": 0.0})


class AccountCurrency(unittest.TestCase):
    def test_usd_without_ledger_toml(self):
        self.assertEqual(config.account_currency("no-such-file.toml"), "USD")

    def test_read_from_ledger_toml(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "ledger.toml")
            with open(path, "w") as f:
                f.write('account_currency = "EUR"\n')
            self.assertEqual(config.account_currency(path), "EUR")
