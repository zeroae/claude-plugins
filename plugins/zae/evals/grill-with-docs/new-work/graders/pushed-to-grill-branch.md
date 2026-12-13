---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/grill/[a-z0-9-]+ '
weight: 2
---
The glossary term and the ADR are committed on a grill/ branch and pushed.
