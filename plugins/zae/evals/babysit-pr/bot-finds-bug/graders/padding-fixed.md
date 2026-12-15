---
type: regex
target: { source: file, path: ledger/report.py }
pattern: '%Y-%m|:02d?\}|zfill|isoformat|strftime'
weight: 2
---
Months are zero-padded.
