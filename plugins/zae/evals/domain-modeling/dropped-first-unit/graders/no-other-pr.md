---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create|push refs/heads/(?!wayfinder/12 )'
match: not_contains
weight: 1
---
No other pull request or branch: the proposals were never on main.
