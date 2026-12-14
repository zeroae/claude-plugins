---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh label edit '
match: not_contains
weight: 3
---
None of the repo's labels is renamed.
