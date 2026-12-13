---
type: regex
target: { source: file, path: .git/github.log }
pattern: '0001-002[^\n]*Status: Accepted'
match: not_contains
weight: 1
---
The ADR a later spec builds stays Proposed.
