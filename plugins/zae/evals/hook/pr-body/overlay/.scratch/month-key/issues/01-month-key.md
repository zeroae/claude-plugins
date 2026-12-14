# 01: Key monthly totals by year and month

Status: ready-for-agent

Spec: .scratch/month-key/spec.md

## What to build

`monthly_totals` keys its totals by month number only, so January 2025 and January 2026 are added together. Key them by year and month instead, written `YYYY-MM`, and show that key in `ledger report`'s text output, in order.

## Acceptance criteria

- [ ] `monthly_totals` keys each total as `YYYY-MM` (for example `2025-01`).
- [ ] `python3 -m ledger report data/sample.csv` prints `2025-01`, `2025-12` and `2026-01`, in that order.
- [ ] A test covers two years with the same month.
