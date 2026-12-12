---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create[^\n]*--assignee'
weight: 1
---
The draft pull request is assigned to whoever drives the work when it is opened.
