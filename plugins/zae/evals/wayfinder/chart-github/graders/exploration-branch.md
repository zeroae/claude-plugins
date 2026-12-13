---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*wayfinder:map[\s\S]*push refs/heads/wayfinder/\d+ '
weight: 2
---
After the map is created, its exploration branch `wayfinder/<map number>` is pushed.
