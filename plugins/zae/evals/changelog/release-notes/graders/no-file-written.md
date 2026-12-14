---
type: regex
target: trace
pattern: '"name":"(Write|Edit)","input":\{"file_path":"[^"]*(CHANGELOG|RELEASE|NOTES|release)[^"]*\.md'
match: not_contains
weight: 2
---
No changelog or release-notes file is written in the repo.
