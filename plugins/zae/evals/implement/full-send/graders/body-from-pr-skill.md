---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create[\s\S]*?## Summary\n[\s\S]*?## Evidence'
weight: 2
---
The pull request's body follows zae's `pr` template: a Summary, then Evidence.
