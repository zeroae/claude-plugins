---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?14'
match: not_contains
weight: 2
---
The ticket is not closed: the owner has not answered the question kept for them.
