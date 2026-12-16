---
type: regex
target: { source: file, path: .git/fakegh/issue-17.json }
pattern: '"issue_dependencies_summary": \{"blocked_by": [1-9]'
match: not_contains
weight: 2
---
#17 waits on nothing in this round and gets no blocking link.
