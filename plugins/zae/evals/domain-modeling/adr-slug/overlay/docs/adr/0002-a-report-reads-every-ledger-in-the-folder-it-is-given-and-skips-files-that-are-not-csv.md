# A report reads every ledger in the folder it is given, and skips files that are not CSV

`ledger report DIR` reads every `*.csv` in DIR and ignores anything else there, so notes and receipts can sit beside the ledgers. Naming each file on the command line was considered and dropped: the books grow by a file a month.
