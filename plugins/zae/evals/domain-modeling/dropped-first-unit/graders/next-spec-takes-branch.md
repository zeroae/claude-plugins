---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue edit #?22\b[^\n]*\n(?:  \| [^\n]*\n)*?  \| [^\n]*Branch:[^\n]*wayfinder/12'
weight: 2
---
Spec #22 names the branch, so its build goes there.
