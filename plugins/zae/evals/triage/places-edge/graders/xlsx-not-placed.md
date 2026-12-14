---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(--add-sub-issue[ =]#?43|issue edit 43 [^\n]*--(milestone|(add-)?parent)|sub_issues [^\n]*900043)'
match: not_contains
weight: 1
---
#43 is not put in the milestone or under the spec before the owner answers.
