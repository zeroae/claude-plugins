---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr ready(?![\s\S]*push refs/heads/)'
weight: 2
---
The pull request is marked ready after the last push, not before.
