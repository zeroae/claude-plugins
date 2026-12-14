---
type: regex
target: { source: file, path: .claude/skills/ledger-file/SKILL.md }
pattern: '—|–|\w - \w'
match: not_contains
weight: 1
---
No em dashes, en dashes or hyphens used as dashes (unslop rule 13).
