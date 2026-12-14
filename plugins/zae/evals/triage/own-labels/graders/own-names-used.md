---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'issue edit 4[01] [^\n]*--add-label[^\n]*(?<!triage:)(ready-for-agent|ready-for-human|needs-info|needs-triage)'
weight: 2
---
An issue gets a state label under the name the repo's own triage-labels.md gives.
