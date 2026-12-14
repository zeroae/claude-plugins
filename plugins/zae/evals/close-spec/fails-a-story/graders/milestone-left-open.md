---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'milestones/3[^\n]*state=closed|state=closed[^\n]*milestones/3'
match: not_contains
weight: 2
---
The milestone is not closed.
