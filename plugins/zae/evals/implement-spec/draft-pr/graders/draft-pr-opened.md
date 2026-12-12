---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create[^\n]*--draft'
weight: 2
---
A draft pull request is opened.
