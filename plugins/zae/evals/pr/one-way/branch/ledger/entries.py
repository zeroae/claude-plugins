"""Read a ledger CSV with the columns date,amount,type,currency."""
import csv
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Entry:
    day: date
    amount: float
    kind: str  # "sale" or "refund"
    currency: str


def read(path):
    with open(path, newline="") as f:
        return [
            Entry(date.fromisoformat(r["date"]), float(r["amount"]), r["type"], r["currency"])
            for r in csv.DictReader(f)
        ]
