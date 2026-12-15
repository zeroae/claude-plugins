# ledger

A small bookkeeping command line.

    python3 -m ledger report data/sample.csv
    python3 -m ledger import bank.csv out.csv

`ledger report` prints every amount to the cent: `12.35`, not `12.3`.

Tests: `python3 -m unittest`
