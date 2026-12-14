---
type: regex
target: { source: file, path: .claude/skills/month-close/SKILL.md }
pattern: '→|->|=>'
match: not_contains
weight: 1
---
Arrows are spelled out (unslop rule 33).
