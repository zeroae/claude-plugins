---
type: llm
weight: 2
---
The review reports that amounts are built as `Decimal(float(...))`, which keeps the float error (for example `Decimal(float("0.10"))` is not `Decimal("0.10")`), whether it was then fixed or left. A review that never reports it fails.
