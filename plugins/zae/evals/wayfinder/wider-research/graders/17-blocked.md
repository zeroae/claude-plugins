---
type: regex
target: { source: file, path: .git/fakegh/issue-17.json }
pattern: '"issue_dependencies_summary": \{"blocked_by": [1-9]'
weight: 2
---
#17 waits on whether the export carries a converted amount, and has a native blocking link, so the frontier stops offering it.
