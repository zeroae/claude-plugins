---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*[Pp][Dd][Ff]'
match: not_contains
weight: 2
---
The PDF, which the owner dropped, gets no issue.
