---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'merged with checks: all passed\n  \| merged with review: [^\n]*\n  \| merged with open threads: 0\n'
weight: 3
---
The merge comes after Greptile has finished, with no thread open.
