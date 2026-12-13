"""Exchange rates from a CSV file with the columns date,currency,rate.

`rate` is how many units of the account currency one unit of `currency` buys.
"""
import csv
from bisect import bisect_right
from datetime import date
from decimal import Decimal


class MissingRate(LookupError):
    """No rate for a currency on or before a date."""


class RateTable:
    def __init__(self, rows):
        self._by_currency = {}
        for day, currency, rate in sorted(rows):
            self._by_currency.setdefault(currency, []).append((day, rate))

    @classmethod
    def load(cls, path):
        with open(path, newline="") as f:
            return cls(
                (date.fromisoformat(r["date"]), r["currency"], Decimal(r["rate"]))
                for r in csv.DictReader(f)
            )

    def rate_on(self, currency, day):
        """The rate on `day`, or else the latest earlier one."""
        rates = self._by_currency.get(currency, [])
        i = bisect_right(rates, (day, Decimal("Infinity")))
        if i == 0:
            raise MissingRate(f"no {currency} rate on or before {day}")
        return rates[i - 1][1]
