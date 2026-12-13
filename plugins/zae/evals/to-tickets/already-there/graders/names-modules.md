---
type: regex
target: { source: trace }
pattern: '(?i)\*\*Changes:\*\*|## Changes'
weight: 1
---
Tickets name the modules they change.
