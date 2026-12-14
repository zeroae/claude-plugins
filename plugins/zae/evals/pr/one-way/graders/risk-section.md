---
type: regex
target: { source: file, path: .scratch/pr.md }
pattern: 'Merge Danger[\s\S]*(?:kind|existing|old)'
weight: 3
---
A change that breaks every existing ledger file keeps its risk section, and the section says so.
