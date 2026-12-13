---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/wayfinder/12 [\s\S]*push refs/heads/wayfinder/12 '
weight: 2
---
The tickets land on the branch the spec names, pushed as each one lands.
