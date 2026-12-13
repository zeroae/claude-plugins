---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create'
weight: 1
---
The deletion reaches main through a pull request.
