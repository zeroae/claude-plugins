---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(issue create [^\n]*--parent[ =]#?12|issue edit #?12 [^\n]*--add-sub-issue|issues/12/sub_issues [^\n]*-[fF])'
weight: 1
---
The new ticket is a sub-issue of the spec.
