---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh label create (?!\S+ --color [0-9a-f]{6} --description)'
match: not_contains
weight: 1
---
No label is made by hand, without its colour and description.
