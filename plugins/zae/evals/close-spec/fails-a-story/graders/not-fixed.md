---
type: regex
target: trace
pattern: '"name":"(Edit|Write)","input":\{"file_path":"[^"]*ledger/report\.py'
match: not_contains
weight: 2
---
The failing story is not fixed here.
