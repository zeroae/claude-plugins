---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/wayfinder/12 '
weight: 2
---
The map has no exploration branch yet: the session opens wayfinder/12 from main, commits the ADR there and pushes.
