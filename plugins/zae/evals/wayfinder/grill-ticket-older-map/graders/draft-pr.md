---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/wayfinder/12 [\s\S]*gh pr create(?=[^\n]*--draft)[^\n]*'
weight: 1
---
A draft pull request is opened from the new exploration branch.
