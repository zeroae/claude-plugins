---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/(?!main )[^\n]*\n(?:  \| adr [^\n]*\n)*?  \| adr docs/adr/0003-003'
weight: 2
---
The ADR spec #22 still relies on stays.
