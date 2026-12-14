---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(issue edit 40 [^\n]*--milestone|issues/40 [^\n]*milestone=)'
match: not_contains
weight: 1
---
#40 is put in no milestone.
