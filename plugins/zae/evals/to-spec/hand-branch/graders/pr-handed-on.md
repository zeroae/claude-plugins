---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr edit (?:#?1\b|https://github\.com/eval-owner/ledger/pull/1\b)(?:(?!\n[0-9.]+ gh )[\s\S])*?(?:[Cc]loses|[Ff]ixes|[Rr]esolves) #\d+'
weight: 2
---
The exploration branch's draft pull request (#1) is rewritten for the first unit, and closes its spec.
