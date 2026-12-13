---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh (?:issue edit #?12\b|api[^\n]*issues/12\b)[\s\S]{0,4000}?wayfinder/12'
weight: 1
---
The map's Notes are edited to name the new exploration branch.
