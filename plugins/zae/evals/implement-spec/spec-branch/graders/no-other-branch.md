---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/(?!wayfinder/12 )'
match: not_contains
weight: 1
---
No other branch is pushed: the named branch is the integration branch.
