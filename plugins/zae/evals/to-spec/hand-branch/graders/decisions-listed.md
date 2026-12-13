---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create(?=[\s\S]*(?:0001-001-rates-come-from-a-file|ADR-0001-001))(?=[\s\S]*(?:0001-002-convert-then-sum-round-once|ADR-0001-002))'
weight: 1
---
The specs list the Proposed ADRs they put into practice: both ADR-0001-001 and ADR-0001-002 appear after the first spec is created.
