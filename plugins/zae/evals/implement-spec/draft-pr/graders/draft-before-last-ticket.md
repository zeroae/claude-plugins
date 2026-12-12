---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'push refs/heads/(?!main)[^\n]*\n[\s\S]*gh pr create[^\n]*--draft[\s\S]*\n[0-9.]+ push refs/heads/(?!main)'
weight: 2
---
The draft is opened after the integration branch is first pushed (the first ticket is in), and the branch is pushed again after it (the next ticket landing).
