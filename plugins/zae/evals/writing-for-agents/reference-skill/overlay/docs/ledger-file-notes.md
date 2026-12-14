# The ledger file, things people get wrong

- one file per month, `data/YYYY-MM.csv`. header is `date,amount,kind,currency`, in that order, always
- date is `YYYY-MM-DD`. nothing else parses
- amount is ALWAYS positive. a refund is `kind` = `refund` with a positive amount, never a negative sale. negative amounts make the report subtract twice
- kind is `sale` or `refund`, lowercase. anything else is counted as a refund by the report (bug, nobody fixed it), so check before adding rows
- currency is a three letter code, `USD` when the bank gives none. the report does not convert, it just adds, so a file with two currencies gives wrong totals
- rows do not need to be sorted
- never edit a file for a month that is already in `inbox/done/` without asking me, that month went to the accountant
