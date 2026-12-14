---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue edit #?12 [^\n]*--body'
match: not_contains
weight: 1
---
The spec's body is left as planned.
