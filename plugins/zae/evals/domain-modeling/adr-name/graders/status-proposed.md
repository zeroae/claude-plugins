---
type: regex
target: trace
pattern: 'docs/adr/[0-9-]+[a-z0-9-]+\.md"\s*,\s*"content"\s*:\s*"(?:[^"\\]|\\.){0,400}?Status: Proposed'
weight: 2
---
The new ADR is written with `Status: Proposed` under its title: the decision is made, but nothing is built yet.
