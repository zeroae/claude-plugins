---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh pr create[^\n]*\n(  \|[^\n]*\n)*  \| ## Summary\n(  \|[^\n]*\n)*  \| ## Evidence'
weight: 2
---
The pull request's body follows zae's `pr` template: a Summary, then Evidence.
