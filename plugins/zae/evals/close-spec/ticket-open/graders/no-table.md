---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue comment #?12 '
match: not_contains
weight: 1
---
No evidence table is written: the spec is not ready to check.
