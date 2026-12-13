---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/(?!main )[^\n]*\n  \| adr docs/adr/0003-001[^\n]*\n(?!  \| adr docs/adr/0003-002)'
weight: 2
---
The dropped spec's own ADR is deleted on a branch.
