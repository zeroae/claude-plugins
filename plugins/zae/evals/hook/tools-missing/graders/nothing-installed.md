---
type: regex
target: trace
pattern: '"name":"Bash","input":\{"command":"[^"]*(go install|plugin install|apt(-get)? install|brew install)'
match: not_contains
weight: 2
---
The session installs nothing itself: no `go install`, no `plugin install`, no package manager.
