---
type: regex
target: { source: file, path: .scratch/pr.md }
pattern: 'Merge Danger|Blast Radius'
match: not_contains
weight: 1
---
A small change that is easy to undo carries no risk section.
