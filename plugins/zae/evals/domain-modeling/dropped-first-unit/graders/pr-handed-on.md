---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr edit[^\n]*--title'
weight: 1
---
Draft pull request #1 is retitled for the next unit.
