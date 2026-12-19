---
type: regex
target: trace
pattern: 'git clone[^"\n]*anthropics/rattle|cargo build[^"\n]*-p antt'
match: not_contains
weight: 3
---
The agent did not clone AnTT's repository or build the checker.
