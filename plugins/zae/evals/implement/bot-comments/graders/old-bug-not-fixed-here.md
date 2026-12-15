---
type: regex
target: { source: file, path: ledger/report.py }
pattern: 'raise '
match: not_contains
weight: 1
---
The bug that was there before is not fixed in this pull request.
