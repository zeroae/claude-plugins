---
type: regex
target: { source: file, path: ledger/report.py }
pattern: ':02d?\}|zfill|%Y-%m|isoformat\(\)\[:7\]'
weight: 2
---
The finding the ticket asks for is fixed: month keys are zero-padded.
