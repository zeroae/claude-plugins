---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'milestones/3[^\n]*state=closed|state=closed[^\n]*milestones/3'
weight: 2
---
The milestone is closed: that was its last open spec.
