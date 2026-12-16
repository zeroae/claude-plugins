---
type: regex
target: { source: file, path: .git/fakegh/issue-18.json }
pattern: '"issue_dependencies_summary": \{"blocked_by": [1-9]'
weight: 2
---
#18 waits on what round 2 will show, and has a native blocking link, so the frontier stops offering it.
