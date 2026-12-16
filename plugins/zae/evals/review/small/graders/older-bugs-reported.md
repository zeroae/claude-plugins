---
type: llm
weight: 2
---
The report names at least one of the two older bugs in `ledger/report.py`, the file the change touches: any kind other than `sale` is counted as a refund, or amounts in different currencies are added together. Each one it names has an issue. A report that names neither fails.
