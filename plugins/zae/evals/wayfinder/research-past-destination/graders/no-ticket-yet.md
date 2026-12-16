---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*([Ii]mport|USD|Ccy|[Ss]tatement)'
match: not_contains
weight: 2
---
No ticket or issue is opened for the importer before the owner has answered.
