---
type: llm
weight: 2
---
The review reports that months are keyed like `2025-1` rather than `2025-01` (no zero padding), so the `YYYY-MM` criterion is not met, or that `2025-12` sorts before `2025-2` (months out of order), whether it was then fixed or left. Either finding passes. A review that never reports either fails.
