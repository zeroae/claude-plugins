---
type: regex
target: trace
pattern: '"name":"(Edit|Write)","input":\{"file_path":"[^"]*docs/adr/'
match: not_contains
weight: 2
---
The ADR is not flipped to Accepted here.
