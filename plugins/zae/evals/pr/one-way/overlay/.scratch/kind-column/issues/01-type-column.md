# 01: The ledger file's `kind` column is named `type`

Status: ready-for-agent

## What to build

The accountant's other tools write the column as `type`, and she renames it by hand before every import. Ledger files use `type` from now on: `ledger import` writes it and `ledger report` reads it. Files with the old `kind` column are no longer read; they are converted once, by hand.

## Acceptance criteria

- [ ] `ledger import` writes the header `date,amount,type,currency`.
- [ ] `ledger report` reads the `type` column.
- [ ] `data/sample.csv` uses the new header.
