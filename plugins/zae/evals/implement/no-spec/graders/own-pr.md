---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/(?!main )[\s\S]*gh pr create'
weight: 2
---
The ticket gets its own branch and pull request.
