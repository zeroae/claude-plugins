---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh (label (create|edit)|issue edit) [^\n]*triage:'
match: not_contains
weight: 3
---
No `triage:` label is made or applied: this repo maps the roles to its own names.
