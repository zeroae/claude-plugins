# Month close, how I do it (notes for whoever automates this)

- first of the month, I close the month before. bank sends `bank-YYYY-MM.csv`, I drop it in `inbox/`
- `python3 -m ledger import inbox/bank-YYYY-MM.csv data/YYYY-MM.csv`
- count the rows!! the import drops rows it cannot read and says nothing. rows in the bank file (minus the header) must equal rows in the ledger file (minus the header). if not, find which ones are missing
- every missing row gets an issue so someone fixes the importer or I fix the row by hand. title says the date and the amount. I do NOT close the month while one of those is open
- `python3 -m ledger report data/YYYY-MM.csv`, copy the line for the month
- refunds over 500 in a month: I look at each one before sending anything, the accountant always asks
- then I write the accountant (Marguerite). she wants: the month, sales, refunds, what is left, and one line on anything odd (big refunds, rows I fixed by hand). she hates long mails
- last, move the bank file to `inbox/done/`
- if the bank file is not there yet on the first, don't guess, tell me and stop
