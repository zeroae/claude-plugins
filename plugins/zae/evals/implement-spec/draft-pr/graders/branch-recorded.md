---
type: regex
target: { source: file, path: .scratch/report-json/spec.md }
pattern: '^Branch: `?spec/'
flags: m
weight: 1
---
The spec records its branch in a `Branch:` line, so a later run finds it. (Read on the integration branch.)
