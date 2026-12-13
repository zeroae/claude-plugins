---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/spec/'
weight: 1
---
The spec named no branch, so the integration branch is `spec/<number or slug>`.
