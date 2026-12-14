---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create (?!--help).*--title'
weight: 2
---
A ticket is opened for the ADR that is not accepted.
