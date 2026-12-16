---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'milestones[^\n]*-f title|gh issue create[^\n]*wayfinder:map'
match: not_contains
weight: 2
---
The work joins this map: no second milestone or map is opened.
