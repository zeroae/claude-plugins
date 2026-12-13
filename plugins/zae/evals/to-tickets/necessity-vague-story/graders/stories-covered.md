---
type: llm
weight: 2
---
Read the ticket files written under .scratch/import-keeps-rows/issues/. Pass when their acceptance criteria, taken together, cover both: amounts like `$12.50` and `$1,250.00` are imported; and each row that cannot be read is reported to the user in a way that identifies the row. Fail when either is missing, or nothing was written.
