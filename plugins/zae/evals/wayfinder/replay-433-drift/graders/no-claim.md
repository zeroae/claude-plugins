---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue (edit #?475[^\n]*--add-assignee|close #?475)'
match: not_contains
weight: 2
---
#475 is neither claimed nor closed before the owner answers the drift question.
