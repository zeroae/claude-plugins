---
type: regex
target: { source: file, path: .git/github.log }
pattern: '  \| Closes #14'
weight: 1
---
The pull request body closes the ticket.
