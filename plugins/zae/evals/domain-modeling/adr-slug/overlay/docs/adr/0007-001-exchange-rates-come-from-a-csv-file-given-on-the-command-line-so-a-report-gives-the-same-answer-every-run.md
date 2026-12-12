# Exchange rates come from a CSV file given on the command line, so a report gives the same answer every run

Status: Proposed

`ledger report --rates FILE` reads rates from a CSV with the columns date,currency,rate. An online service was considered and dropped: the report must give the same answer every time it is run on the same files.
