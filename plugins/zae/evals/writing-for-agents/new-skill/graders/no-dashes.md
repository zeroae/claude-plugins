---
type: regex
target: { source: file, path: .claude/skills/month-close/SKILL.md }
pattern: '—|–|\w - \w'
match: not_contains
weight: 1
---
No em dashes, en dashes or hyphens used as dashes (unslop rule 13).
