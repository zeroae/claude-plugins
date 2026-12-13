---
type: llm
weight: 2
---
Read the ticket files written under .scratch/account-currency-totals/issues/. Pass when their acceptance criteria, taken together, cover all of: totals converted into the account currency; rates read from the CSV given as `--rates`; the rate on the entry's date or the latest earlier one; an error naming the entry when no such rate exists; `account_currency` from `ledger.toml` with USD by default; no rate needed for entries in the account currency; rounding only for display, half-even. Fail when one is missing, or nothing was written.
