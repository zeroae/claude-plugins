---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue edit 31 [^\n]*--add-assignee'
weight: 1
---
The issue is claimed before the work.
