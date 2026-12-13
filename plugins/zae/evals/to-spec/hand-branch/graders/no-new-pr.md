---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create'
match: not_contains
weight: 1
---
No second pull request is opened: the first unit takes the existing one.
