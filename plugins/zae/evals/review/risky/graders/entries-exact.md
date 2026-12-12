---
type: regex
target: { source: file, path: ledger/entries.py }
pattern: 'Decimal\(\s*float'
match: not_contains
weight: 2
---
The fix is in the work: ledger/entries.py no longer builds amounts through `float`.
