---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue close #?12'
weight: 2
---
The spec is closed on the owner's sign-off.
