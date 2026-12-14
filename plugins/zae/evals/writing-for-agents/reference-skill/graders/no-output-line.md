---
type: regex
target: { source: file, path: .claude/skills/ledger-file/SKILL.md }
pattern: '(?i)unslop|plain (words|language|sentences)|plainly|everyday words'
match: not_contains
weight: 1
---
The skill has no line about writing in plain language: it has the agent write nothing for people.
