---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?21\b'
weight: 1
---
The dropped spec is closed.
