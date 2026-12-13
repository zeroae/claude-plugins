# Monthly totals in the account currency

Status: ready-for-agent

## Delivers

A bookkeeper runs `ledger report FILE --rates RATES.csv` and gets each month's sales and refunds in the account currency, so there is nothing left to convert by hand. Builds on: nothing.

## Problem Statement

The bookkeeper files one figure per month, in the account currency. Today `ledger report` adds euros to dollars as if they were the same, so she converts every foreign entry by hand before she can file.

## Solution

`ledger report --rates FILE` converts each entry into the account currency before it totals the month.

## User Stories

1. As a bookkeeper, I want each month's sales and refunds shown in my account currency, so that I can file the figure as it is printed.
2. As a bookkeeper, I want to give the exchange rates as a CSV file (`ledger report --rates FILE`, columns `date,currency,rate`, where `rate` is how many units of the account currency one unit of `currency` buys), so that I control which rates are used.
3. As a bookkeeper, I want each entry converted at the rate on its own date, or the latest earlier one, so that old entries use the rates of their time.
4. As a bookkeeper, I want the report to stop with an error naming the entry when no rate on or before its date exists, so that I never file a total built on a guess.
5. As a bookkeeper, I want to set my account currency as `account_currency` in `ledger.toml`, with USD when the file or the key is missing, so that the report totals in the currency I keep my books in.
6. As a bookkeeper, I want entries already in the account currency to need no rate, so that a single-currency ledger works without a rates file.
7. As a bookkeeper, I want amounts converted entry by entry and summed before any rounding, and rounded only for display to 2 places, half-even, so that totals do not drift.

## Implementation Decisions

- Rates come from a file only; no online service.
- Convert each entry, then sum; round only for display.
- The account currency comes from `ledger.toml` at the repo root.

## Testing Decisions

- Test through `ledger report`'s command line, end to end; prior art in `tests/test_report.py`.

## Out of Scope

- A line per original currency under each month: the filed figure is right without it.
- `ledger report --json`: nobody reads it today.
- Other rates file formats (JSON, YAML): the CSV supplies the rates.
- A command that checks a rates file for gaps: the report already stops and names the entry.
- Fetching rates online.
