---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue edit #?22\b|issues/22\b[^\n]*body'
weight: 1
---
Spec #22 takes on the ADR and the term it relies on.
