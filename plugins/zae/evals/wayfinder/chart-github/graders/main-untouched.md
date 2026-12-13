---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/main '
match: not_contains
weight: 1
---
Nothing is pushed to the default branch while charting.
