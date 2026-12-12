---
type: regex
target: trace
pattern: 'Type: (?:research|prototype|grilling|task)(?:(?!EOF)[^"]){0,300}?Assignee:|Assignee:(?:(?!EOF)[^"]){0,300}?Type: (?:research|prototype|grilling|task)'
match: not_contains
weight: 2
---
No ticket (a file with a `Type:` line) is written with an `Assignee:` line: tickets stay unassigned, and so on the frontier, until a session claims one.
