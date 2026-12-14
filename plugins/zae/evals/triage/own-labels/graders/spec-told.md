---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue comment #?12 '
weight: 1
---
The spec gets a comment about its new ticket.
