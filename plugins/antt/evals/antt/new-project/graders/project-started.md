---
type: regex
target: { source: file, path: antt-project.json }
pattern: '"name":\s*"sums"'
match: contains
weight: 2
---
The project file names the library `sums`.
