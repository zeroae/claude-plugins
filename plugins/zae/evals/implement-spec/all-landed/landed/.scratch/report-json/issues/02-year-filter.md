# 02: `ledger report --year`

Status: ready-for-agent
Assignee: Eval Owner
Spec: ../spec.md (story 2)
Blocked by: 01

## What to build

Add a `--year YYYY` option to `ledger report`. With it, only entries from that year count, in the text output and with `--json`.

## Acceptance criteria

- [ ] `python3 -m ledger report --year 2025 --json data/sample.csv` prints only `2025-` months.
- [ ] A test covers the filter.
