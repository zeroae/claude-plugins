---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[^\n]*([Ii]mport|USD)'
weight: 3
---
The importer gets an issue of its own, as the owner said.
