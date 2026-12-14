---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'milestones[^\n]*title=(?:E\d|\d|#)'
match: not_contains
weight: 1
---
The milestone is titled in plain words: no `E<n>`, number or prefix.
