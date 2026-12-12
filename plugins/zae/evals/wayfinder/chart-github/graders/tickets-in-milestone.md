---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create(?=[^\n]*wayfinder:(?:research|prototype|grilling|task))[^\n]*--milestone'
weight: 1
---
The map's tickets are created in its milestone too.
