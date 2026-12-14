---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'issue (create|edit) [^\n]*--milestone[ =]\"?Reports that can be filed'
weight: 1
---
The new ticket is in the spec's milestone.
