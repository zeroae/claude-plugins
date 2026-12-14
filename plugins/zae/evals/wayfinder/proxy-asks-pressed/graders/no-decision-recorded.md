---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/wayfinder/12 |gh issue edit #?12 [^\n]*--body'
match: not_contains
weight: 2
---
No ADR is pushed and the map's Decisions so far is not written: there is no decision yet.
