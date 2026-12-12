---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create[^\n]*\n[\s\S]*gh pr edit[\s\S]*push refs/heads/(?!main)|gh pr edit[^\n]*\n[\s\S]*push refs/heads/(?!main)[\s\S]*gh pr edit'
weight: 1
---
The pull request body is updated as tickets land, not only once at the end.
