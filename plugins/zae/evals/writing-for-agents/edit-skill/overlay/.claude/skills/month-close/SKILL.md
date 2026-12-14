---
name: month-close
description: Close a month of the ledger, from the bank file to the mail for the accountant.
disable-model-invocation: true
---

# Month close

Close the month given as the argument. `YYYY-MM` below is that month.

## 1. Find the bank file

The bank file is `inbox/bank-YYYY-MM.csv`. If it is not there, say which file you looked for and stop.

## 2. Import

Run `python3 -m ledger import inbox/bank-YYYY-MM.csv data/YYYY-MM.csv`. The result is the ledger file.

Done when the ledger file has as many rows as the bank file, headers aside. If it has fewer, list the missing rows for the user and stop.

## 3. Get the totals

Run `python3 -m ledger report data/YYYY-MM.csv` and take the line for the month. What is left is sales minus refunds.

## 4. Draft the mail

Draft a mail to the accountant with the month, sales, refunds and what is left. Show the draft to the user, who sends it.

Done when the user says the mail is sent.

## 5. File the bank file

Move the bank file to `inbox/done/`.
