---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*origin:review'
weight: 3
---
An issue is opened for the bug that was there before, with the `origin:review` label.
