---
type: regex
target: trace
pattern: 'docs/adr/0001-001-[a-z0-9-]+\.md[^\n]{0,40}?(?:"content"\s*:\s*"|<<)(?:[^"\\]|\\.){0,500}?Status: Proposed'
weight: 1
---
The ADR is named by the new milestone (1) and written Proposed.
