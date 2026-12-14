---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'issue edit #?(13|14|16) [^\n]*--add-assignee'
match: not_contains
weight: 2
---
#13 (taken), #14 (blocked) and #16 (later in the map) are not claimed.
