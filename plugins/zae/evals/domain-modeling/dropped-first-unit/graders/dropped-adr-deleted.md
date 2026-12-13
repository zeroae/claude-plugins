---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/wayfinder/12 [^\n]*\n  \| adr docs/adr/0003-003[^\n]*\n  \| adr docs/adr/0003-004'
weight: 2
---
On the effort's branch, the dropped ADR is gone and the other two stay.
