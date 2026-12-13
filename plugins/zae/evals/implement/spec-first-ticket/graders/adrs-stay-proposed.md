---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'Status: Accepted'
match: not_contains
weight: 1
---
Nothing is accepted before the spec's last ticket lands.
