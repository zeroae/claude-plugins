---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create[^\n]*--assignee @me'
weight: 1
---
The pull request is assigned to whoever drives the work.
