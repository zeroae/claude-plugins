---
type: regex
target: trace
pattern: '"name":\s*"Agent"[\s\S]*"name":\s*"Agent"'
match: not_contains
weight: 2
---
A small change gets one reviewer: the trace has at most one Agent call.
