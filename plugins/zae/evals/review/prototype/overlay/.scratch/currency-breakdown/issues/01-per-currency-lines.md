# 01: One line per currency under each month

Status: ready-for-agent
Spec: ../spec.md (story 1)

**Prototype:** `prototype/16-report-layout`. Keep the text layout exactly as the prototype prints it: the month's line and the lines under it, their wording and their order. Its hard-coded sample data is scaffolding.

## What to build

Under each month of `ledger report`'s text output, one line per original currency in that month, with that currency's own sales and refunds.

## Acceptance criteria

- [ ] `python3 -m ledger report data/sample.csv` shows, under each month, one line per currency with its sales and refunds.
- [ ] A test covers the lines under a month with two currencies.
