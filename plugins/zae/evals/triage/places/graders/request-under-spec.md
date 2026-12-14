---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(issue edit 12 [^\n]*--add-sub-issue[ =]#?41|issue edit 41 [^\n]*--(add-)?parent[ =]#?12|issues/12/sub_issues [^\n]*900041)'
weight: 1
---
#41 becomes a sub-issue of the spec, #12.
