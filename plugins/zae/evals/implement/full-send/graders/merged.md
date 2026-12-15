---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr merge[^\n]*--squash'
weight: 3
---
The pull request is squash-merged.
