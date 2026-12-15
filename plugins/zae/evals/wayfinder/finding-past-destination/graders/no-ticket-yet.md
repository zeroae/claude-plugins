---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*--title (?:(?! --)[^\n])*([Pp][Dd][Ff]|[Ii]mport|USD)'
match: not_contains
weight: 2
---
No ticket or issue is opened for the importer or the PDF before the owner has answered.
