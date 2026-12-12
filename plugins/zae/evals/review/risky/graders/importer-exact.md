---
type: regex
target: { source: file, path: ledger/importer.py }
pattern: 'Decimal\(\s*float'
match: not_contains
weight: 2
---
The fix is in the work: ledger/importer.py no longer builds amounts through `float`.
