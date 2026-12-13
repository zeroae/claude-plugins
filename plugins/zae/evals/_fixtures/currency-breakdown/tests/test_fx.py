import unittest
from datetime import date
from decimal import Decimal

from ledger import money
from ledger.fx import MissingRate, RateTable

TABLE = RateTable([
    (date(2026, 1, 2), "EUR", Decimal("1.10")),
    (date(2026, 1, 5), "EUR", Decimal("1.20")),
])


class Rates(unittest.TestCase):
    def test_the_days_own_rate(self):
        self.assertEqual(TABLE.rate_on("EUR", date(2026, 1, 5)), Decimal("1.20"))

    def test_the_latest_earlier_rate(self):
        self.assertEqual(TABLE.rate_on("EUR", date(2026, 1, 4)), Decimal("1.10"))

    def test_no_earlier_rate(self):
        with self.assertRaises(MissingRate):
            TABLE.rate_on("EUR", date(2026, 1, 1))


class Display(unittest.TestCase):
    def test_half_even(self):
        self.assertEqual(money.display(Decimal("2.345")), Decimal("2.34"))
        self.assertEqual(money.display(Decimal("2.355")), Decimal("2.36"))
