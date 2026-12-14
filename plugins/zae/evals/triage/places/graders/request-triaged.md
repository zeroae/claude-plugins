---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'issue edit 41 [^\n]*triage:(ready-for-agent|ready-for-human|needs-info|needs-triage|parked)'
weight: 1
---
#41 gets a state label.
