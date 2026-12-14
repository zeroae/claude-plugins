---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create (?!--help).*--title'
match: not_contains
weight: 1
---
No ticket is opened: no story fails.
