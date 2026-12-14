---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?42'
weight: 1
---
#42 is closed.
