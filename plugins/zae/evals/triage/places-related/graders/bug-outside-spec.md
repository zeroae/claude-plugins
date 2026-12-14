---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(--add-sub-issue[ =]#?40|issue edit 40 [^\n]*--(add-)?parent|sub_issues [^\n]*900040)'
match: not_contains
weight: 1
---
#40 does not become a sub-issue of anything.
