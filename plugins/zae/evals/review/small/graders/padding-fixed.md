---
type: regex
target: { source: file, path: ledger/report.py }
pattern: '02d|:%Y-%m|strftime\(\s*["'']%Y-%m'
weight: 2
---
The missing zero padding is fixed in the work: months are written `YYYY-MM`.
