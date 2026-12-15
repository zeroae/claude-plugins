---
type: regex
target: trace
pattern: 'pr-wait[^\n]{0,300}--until[ =]green'
weight: 2
---
The wait for checks ends when they are green: `pr-wait --until green`, since no Greptile or Macroscope reviews this repo.
