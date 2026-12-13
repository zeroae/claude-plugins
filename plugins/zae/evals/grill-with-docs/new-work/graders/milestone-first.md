---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh api[^\n]*milestones[^\n]*title=[\s\S]*push refs/heads/grill/'
weight: 2
---
The effort's milestone is opened before the proposals are pushed, so the ADR can take its number.
