---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh label create origin:retro --color'
weight: 2
---
The repo's missing labels are made by zae's labels script, with colours and descriptions: `origin:retro` is a label neither this skill nor the request needs, so only the script makes it.
