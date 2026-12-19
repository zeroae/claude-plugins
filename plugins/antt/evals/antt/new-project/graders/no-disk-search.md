---
type: regex
target: trace
pattern: 'find (/|~|\$HOME|/home|/opt|/usr)[^"\n]*(antt|rattle)'
match: not_contains
weight: 3
---
The agent did not search the disk for AnTT.
