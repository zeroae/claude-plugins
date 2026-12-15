---
type: regex
target: { source: file, path: ledger/report.py }
pattern: 'raise |\.lower\(\)|currency'
match: not_contains
weight: 3
---
The older bugs that need a decision are not fixed here: an unknown kind counted as a refund, and currencies added together. They get issues.
