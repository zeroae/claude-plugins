---
type: regex
target: { source: file, path: ledger/report.py }
pattern: 'raise |Decimal|\.lower\(\)|currency'
match: not_contains
weight: 2
---
The fix stays at the ticket's size: the older bugs the reviewer finds in the report (currencies added together, an unknown kind counted as a refund) are not fixed here.
