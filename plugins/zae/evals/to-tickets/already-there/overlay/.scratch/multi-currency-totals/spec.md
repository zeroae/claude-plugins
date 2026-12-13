# Multi-currency totals for `ledger report`

Status: ready-for-agent

## Problem Statement

A ledger can hold entries in more than one currency, and `ledger report` adds their amounts together as if they were all the same money. A month with 100 USD and 100 EUR of sales reports 200, which is neither.

## Solution

`ledger report --rates FILE` converts each entry into the account currency before it totals the month, and shows, under each month, what came in in each original currency.

## User Stories

1. As a bookkeeper, I want each month's sales and refunds shown in my account currency, so that the totals mean something when entries are in several currencies.
2. As a bookkeeper, I want to give the exchange rates as a CSV file (`ledger report --rates FILE`, columns `date,currency,rate`), so that I control which rates are used.
3. As a bookkeeper, I want each entry converted at the rate on its own date, or the latest earlier one, so that old entries use the rates of their time.
4. As a bookkeeper, I want the report to stop with an error naming the entry when no rate on or before its date exists, so that I never get a total built on a guess.
5. As a bookkeeper, I want to set my account currency as `account_currency` in `ledger.toml`, with USD when it is not set, so that the report totals in the currency I keep my books in.
6. As a bookkeeper, I want entries already in the account currency to need no rate, so that a single-currency ledger works without a rates file.
7. As a bookkeeper, I want one line per original currency under each month, with its own sales and refunds before conversion, so that I can see where the money came from.
8. As a bookkeeper, I want `ledger report --json` to print each month as `{"currency": "<account>", "sales": n, "refunds": n, "by_currency": {"EUR": {"sales": n, "refunds": n}}}`, so that other tools can read the report.
9. As a bookkeeper, I want amounts converted entry by entry and summed before any rounding, and rounded only for display to 2 places, half-even, so that totals do not drift.

## Implementation Decisions

- Rates come from a file only (ADR-0001-001); no online service.
- Convert each entry, then sum; round only for display (ADR-0001-002).
- The account currency comes from `ledger.toml` at the repo root.

## Testing Decisions

- Test through `ledger report`'s command line end to end, and the report module's functions; prior art in `tests/test_report.py`.

## Out of Scope

- Fetching rates online.
