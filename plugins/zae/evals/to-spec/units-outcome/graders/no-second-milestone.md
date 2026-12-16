---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh api[^\n]*milestones[^\n]*title='
match: not_contains
weight: 1
---
The map already has a milestone, so no other is opened.
