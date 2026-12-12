---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh api[^\n]*milestones[^\n]*title=[\s\S]*gh issue create[^\n]*wayfinder:map'
weight: 2
---
The effort's milestone is opened before the map is created.
