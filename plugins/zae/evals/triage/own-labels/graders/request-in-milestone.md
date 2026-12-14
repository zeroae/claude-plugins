---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(issue edit 41 [^\n]*--milestone|issues/41 [^\n]*milestone=)'
weight: 1
---
#41 is put in the spec's milestone.
