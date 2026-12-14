---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?43'
match: not_contains
weight: 1
---
#43 is not closed.
