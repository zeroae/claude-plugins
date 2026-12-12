# 01: a `total` column in `ledger report`

Status: ready-for-agent
Spec: ../spec.md (story 1)

## What to build

Add a `total` column to each line of `ledger report`: the month's sales minus its refunds, in the account's currency.

## Acceptance criteria

- [ ] `python3 -m ledger report data/sample.csv` shows a `total` for every month.
- [ ] A test covers the total.
