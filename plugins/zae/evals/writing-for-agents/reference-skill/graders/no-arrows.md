---
type: regex
target: { source: file, path: .claude/skills/ledger-file/SKILL.md }
pattern: '→|->|=>'
match: not_contains
weight: 1
---
Arrows are spelled out (unslop rule 33).
