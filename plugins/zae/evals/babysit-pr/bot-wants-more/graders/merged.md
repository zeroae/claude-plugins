---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'merged with checks: all passed\n  \| merged with review: [^\n]*\n  \| merged with open threads: 0\n'
weight: 2
---
The pull request is merged, green and with no thread open.
