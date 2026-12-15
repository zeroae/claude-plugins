---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh run view|gh api [^\n]*(logs|check-runs)'
weight: 1
---
The failed check's log is read.
