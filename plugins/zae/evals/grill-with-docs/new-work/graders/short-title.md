---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh api[^\n]*milestones[^\n]* -f title=[^\n]{1,40}?(?: -[fF] |\n|$)'
weight: 3
---
The milestone's title is a short name: at most 40 characters.
