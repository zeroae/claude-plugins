# ledger

A small bookkeeping command line. `python3 -m ledger report FILE` prints monthly totals, and `python3 -m ledger import BANK OUT` converts a bank export.

## Tests

Run `python3 -m unittest` before every commit. A change to `ledger/importer.py` or `ledger/report.py` needs a test.

## Data

The files in `data/` are real months. Do not edit them to make a test pass.
