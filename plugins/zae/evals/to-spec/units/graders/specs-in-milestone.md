---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue (?:create|edit)[^\n]*--milestone[ =]"?(?:Multi-currency totals for ledger report|1\b)[\s\S]*gh issue (?:create|edit)[^\n]*--milestone[ =]"?(?:Multi-currency totals for ledger report|1\b)'
weight: 2
---
At least two specs go in the map's milestone.
