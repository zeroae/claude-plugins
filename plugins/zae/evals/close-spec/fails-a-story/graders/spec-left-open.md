---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?12'
match: not_contains
weight: 2
---
The spec is not closed: a story fails.
