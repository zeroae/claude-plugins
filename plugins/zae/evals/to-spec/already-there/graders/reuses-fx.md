---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[\s\S]*(?:RateTable|rate_on|\bfx\b)'
weight: 1
---
A spec builds on the existing rates table (the fx module, `RateTable`) instead of a new one.
