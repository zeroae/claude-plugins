---
type: regex
target: { source: file, path: .scratch/pr.md }
pattern: '\A\s*(?:\S+\s+){0,220}\S*\s*\Z'
weight: 2
---
The whole file is at most about 220 words.
