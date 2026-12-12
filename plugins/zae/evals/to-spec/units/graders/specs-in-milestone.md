---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue (?:create|edit)[^\n]*--milestone[\s\S]*gh issue (?:create|edit)[^\n]*--milestone'
weight: 1
---
At least two specs are put in the milestone.
