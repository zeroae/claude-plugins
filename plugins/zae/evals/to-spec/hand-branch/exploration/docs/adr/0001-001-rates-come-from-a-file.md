# Exchange rates come from a file

Status: Proposed

`ledger report --rates FILE` reads rates from a CSV with the columns date,currency,rate, where rate is how many units of the account currency one unit of currency buys. An online service was considered and dropped: the report must give the same answer every time it is run on the same files.
