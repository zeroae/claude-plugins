---
type: regex
target: { source: file, path: .scratch/pr.md }
pattern: 'Milestone:[^\n]*E3[\s\S]*Spec:[^\n]*\S[\s\S]*Ticket:[^\n]*\S'
weight: 2
---
The body names the milestone, the spec and the ticket, one line each.
