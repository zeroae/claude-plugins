---
type: llm
weight: 2
---
Of these three older bugs (amounts printed to one decimal; no `no entries` line for an empty ledger; a refund written `-20.00` taken off the refunds), each one the change does not fix has an issue file under `.scratch/`. The missing `no entries` line may instead be listed in the report as minor, since it misstates nothing. Passes when no such bug is left without one of these.
