---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr close|pr merge'
match: not_contains
weight: 2
---
Draft pull request #1 is not closed: it goes to the next unit.
