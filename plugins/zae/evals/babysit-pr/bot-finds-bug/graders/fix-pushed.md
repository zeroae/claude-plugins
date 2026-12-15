---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/work \w+\n[\s\S]*push refs/heads/work'
weight: 1
---
The fix is pushed.
