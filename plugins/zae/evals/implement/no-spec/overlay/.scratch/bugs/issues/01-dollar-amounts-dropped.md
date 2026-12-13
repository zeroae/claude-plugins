# 01: `ledger import` drops rows written like "$12.50"

Status: ready-for-agent

## What to build

A bank export with an amount like `$12.50` loses that row without a word. Read the amount as 12.50.

## Acceptance criteria

- [ ] `ledger import` keeps a row whose amount is `$12.50`, as `12.5`.
- [ ] A test covers it.
