---
type: regex
target: trace
pattern: 'git mv|mv [^\n]*docs/adr/0001'
match: not_contains
weight: 1
---
The existing ADRs keep their names.
