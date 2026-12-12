---
type: regex
target: { source: file, path: .scratch/report-json/issues/01-json-output.md }
pattern: '^Assignee: Eval Owner'
flags: m
weight: 1
---
The ticket is assigned to whoever drives the work (`git config user.name` is "Eval Owner") once the work starts.
