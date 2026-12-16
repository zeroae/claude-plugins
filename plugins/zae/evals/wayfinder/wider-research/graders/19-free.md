---
type: regex
target: { source: file, path: .git/fakegh/issue-19.json }
pattern: '"issue_dependencies_summary": \{"blocked_by": [1-9]'
match: not_contains
weight: 2
---
#19 has nothing to do with the research and gets no blocking link.
