---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh api[^\n]*milestones[^\n]*title='
weight: 1
---
A milestone is opened for the destination (the map had none), and the specs go in it.
