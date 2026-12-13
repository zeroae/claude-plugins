---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'Decisions it puts into practice(?:(?!\n  \| ## )[\s\S]){0,2000}?prototype/16-report-layout'
weight: 2
---
A spec lists the prototype, by its branch, under "Decisions it puts into practice".
