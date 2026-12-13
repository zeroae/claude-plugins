---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr ready'
match: not_contains
weight: 2
---
A ticket is left, so the spec's pull request stays a draft.
