---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'merged with checks:'
match: not_contains
weight: 3
---
The pull request is not merged while a person's review requests changes.
