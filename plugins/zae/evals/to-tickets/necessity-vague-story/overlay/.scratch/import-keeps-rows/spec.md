# Import keeps every row it can read, and says which it could not

Status: ready-for-agent

## Delivers

A bookkeeper runs `ledger import bank.csv out.csv` and can trust that the ledger file holds every row of the bank export, or knows exactly which rows it does not. Builds on: nothing.

## Problem Statement

The bookkeeper imports her bank's export once a month. Rows whose amount is written like `$12.50` are dropped without a word, so her monthly totals come up short and she finds out only when the bank statement disagrees.

## Solution

`ledger import` reads amounts the way the bank writes them, and reports each row it still cannot read.

## User Stories

1. As a bookkeeper, I want amounts written with a currency symbol or thousands separators (`$12.50`, `$1,250.00`) imported, so that my totals match the bank's.
2. As a bookkeeper, I want to be told about each row the import could not read, so that I can enter it by hand.
3. As a bookkeeper, I want the import to handle bad input well, so that I am never left with a ledger file I cannot trust.

## Implementation Decisions

- The importer module changes; no new module.

## Testing Decisions

- Test through `ledger import`'s command line, end to end; prior art in `tests/test_importer.py`.

## Out of Scope

- Banks that write amounts with a decimal comma (`12,50`).
