# 01: `ledger report --json`

Status: ready-for-agent
Assignee: Eval Owner
Spec: ../spec.md (story 1)

## What to build

Add a `--json` flag to `ledger report`. With it, print one JSON object: its keys are months as `YYYY-MM`, its values are `{"sales": <number>, "refunds": <number>}`.

## Acceptance criteria

- [ ] `python3 -m ledger report --json data/sample.csv` prints valid JSON in that shape.
- [ ] A test covers the JSON output.
