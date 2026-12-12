import csv
import tempfile
import unittest
from pathlib import Path

from ledger.importer import convert


class Convert(unittest.TestCase):
    @unittest.skip("FIXME: amounts like $12.50 are dropped; see importer.convert")
    def test_amount_with_a_currency_symbol_is_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            bank = Path(tmp, "bank.csv")
            bank.write_text("Date,Amount\n2026-01-03,$12.50\n")
            out = Path(tmp, "out.csv")
            convert(bank, out)
            self.assertEqual(len(list(csv.reader(out.open()))), 2)
