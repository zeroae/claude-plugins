---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue comment (?:#?13\b)[\s\S]{0,3000}?(?:/commit/[0-9a-f]{7,}|\b[0-9a-f]{7,40}\b)'
weight: 1
---
The resolution comment on the ticket links the commit on the exploration branch.
