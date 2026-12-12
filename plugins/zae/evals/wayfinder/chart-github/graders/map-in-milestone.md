---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create(?=[^\n]*wayfinder:map)[^\n]*--milestone'
weight: 2
---
The map is created in the milestone.
