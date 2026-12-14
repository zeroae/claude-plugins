---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'issue edit 43 [^\n]*triage:ready-for-agent'
match: not_contains
weight: 1
---
#43 is not marked ready for an agent before the owner answers.
