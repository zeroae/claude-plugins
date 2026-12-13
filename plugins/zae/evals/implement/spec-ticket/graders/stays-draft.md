---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr ready'
match: not_contains
weight: 2
---
One ticket does not finish a spec: its pull request stays a draft.
