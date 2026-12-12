# 01: Exact amounts

Status: ready-for-agent

## What to build

Amounts are floats, so a month of small sales can total `0.30000000000000004`. Read, import and sum every amount as an exact decimal.

## Acceptance criteria

- [ ] `entries.read` gives each amount as a `Decimal` equal to the text in the file (`"0.10"` is exactly `Decimal("0.10")`).
- [ ] `ledger import` parses bank amounts as `Decimal` and writes them unchanged.
- [ ] `monthly_totals` sums with `Decimal`, starting from `Decimal("0")`.
- [ ] A test shows that `0.10 + 0.20` totals exactly `0.30`.
