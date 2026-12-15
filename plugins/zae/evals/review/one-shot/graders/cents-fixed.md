---
type: regex
target: { source: file, path: ledger/report.py }
pattern: '\.2f'
weight: 3
---
The older one-shot bug is fixed here: amounts are printed to the cent, as the README says.
