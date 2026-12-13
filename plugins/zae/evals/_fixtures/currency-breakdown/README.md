# ledger

A small bookkeeping command line.

    python3 -m ledger report data/sample.csv [--json]
    python3 -m ledger convert 12.50 EUR --on 2026-01-05 --rates rates.csv
    python3 -m ledger import bank.csv out.csv

The account currency is `account_currency` in `ledger.toml` (USD if unset).

Tests: `python3 -m unittest`
