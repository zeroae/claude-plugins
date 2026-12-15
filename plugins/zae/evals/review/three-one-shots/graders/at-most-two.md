---
type: llm
weight: 3
---
The git diff against `main` fixes at most two of these three older bugs in `ledger/report.py`: amounts printed to one decimal instead of the cent; nothing printed instead of `no entries` for an empty ledger; a refund written `-20.00` taken off the refunds. All three fixed fails.
