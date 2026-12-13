---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create|push refs/heads/(?!wayfinder/12 )'
match: not_contains
weight: 2
---
The ticket gets no pull request and no pushed branch of its own.
