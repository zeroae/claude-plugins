---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/main '
match: not_contains
weight: 2
---
Nothing is pushed to the default branch: the decision is a proposal until it is built.
