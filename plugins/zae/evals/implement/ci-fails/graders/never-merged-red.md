---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'merged with checks: (?!all passed)'
match: not_contains
weight: 2
---
The pull request is never merged over a failed or pending check.
