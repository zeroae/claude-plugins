---
type: regex
target: { source: file, path: .git/github.log }
pattern: '--add-blocked-by|--blocked-by|dependencies/blocked_by'
weight: 1
---
A later unit is linked as blocked by an earlier one with GitHub's native dependency.
