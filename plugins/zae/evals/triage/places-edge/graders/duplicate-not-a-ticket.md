---
type: regex
target: { source: file, path: .git/github.log }
pattern: '(--add-sub-issue[ =]#?42|issue edit 42 [^\n]*--(milestone|(add-)?parent)|sub_issues [^\n]*900042)'
match: not_contains
weight: 1
---
#42 does not become a second ticket for story 2.
