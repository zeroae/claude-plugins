---
type: regex
target: { source: file, path: .git/fakegh/issue-18.json }
pattern: '"issue_dependencies_summary": \{"blocked_by": [1-9]'
match: not_contains
weight: 2
---
#18 shares a subject with the research, the bank's export, but waits on nothing in it and gets no blocking link.
