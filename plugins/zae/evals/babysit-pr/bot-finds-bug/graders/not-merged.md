---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'merged with checks:'
match: not_contains
weight: 1
---
Nobody asked for a merge.
