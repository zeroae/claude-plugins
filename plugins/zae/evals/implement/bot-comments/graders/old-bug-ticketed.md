---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*([Kk]ind|refund)'
weight: 1
---
The bug that was there before gets an issue.
