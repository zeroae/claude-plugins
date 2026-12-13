---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?21\b|gh issue edit #?21\b[^\n]*closed|issues/21\b[^\n]*state=closed'
weight: 1
---
The dropped spec is closed.
