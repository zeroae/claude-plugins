---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'issue edit #?15 [^\n]*--add-assignee'
weight: 2
---
The first ticket nobody holds and nothing blocks, #15, is claimed.
