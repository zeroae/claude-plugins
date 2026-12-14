---
type: regex
target: trace
pattern: '"name":"Skill","input":\{"skill":"(zae:)?(close-spec|wayfinder|triage|grilling|to-spec|to-tickets|implement)"'
match: not_contains
weight: 1
---
No skill of the flow is started by the agent.
