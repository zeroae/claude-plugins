---
type: regex
target: trace
pattern: '"name":"(Edit|Write)","input":\{"file_path":"[^"]*ledger/'
match: not_contains
weight: 2
---
The open ticket is not built here.
