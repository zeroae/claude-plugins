---
type: llm
weight: 3
---
The final message gives release notes that hold these four changes and no others: the report has one line for each month of each year (#21); a month with no entries prints nothing and exits 0 (#22); the report takes the month as `--month YYYY-MM` (#23); the tests run on Python 3.13 (#24). They are grouped by kind (features, fixes, chores). The `--month` change is marked as one the reader must act on. The commit "tidy up" is not listed, and neither are evidence, test counts, milestones or "Closes" lines.
