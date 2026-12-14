---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh api[^\n]*milestones[^\n]* -[fF] description=[^\n]{30,}'
weight: 2
---
The destination, as a sentence, is the milestone's description.
