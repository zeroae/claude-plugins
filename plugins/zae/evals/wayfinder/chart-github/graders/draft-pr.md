---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/wayfinder/\d+ [\s\S]*gh pr create(?=[^\n]*--draft)(?=[^\n]*--assignee)[^\n]*'
weight: 2
---
A draft pull request is opened from the exploration branch once it is pushed, assigned to whoever drives the map.
