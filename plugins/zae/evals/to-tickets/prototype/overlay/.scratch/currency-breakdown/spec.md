# Spec: each month broken down by currency in `ledger report`

Status: ready-for-agent

## Delivers

Under each month of `ledger report`, one line per original currency with its own sales and refunds, in the text output and in `--json`. Builds on: nothing.

## Decisions it puts into practice

- Prototype `prototype/16-report-layout` (wayfinder #16, how the report shows several currencies). Keep the text layout exactly as the prototype prints it: the month's line and the lines under it, their wording and their order. Its hard-coded sample data is scaffolding.

## Problem Statement

A ledger can hold entries in several currencies, and `ledger report` adds them into one number per month with no way to see where the money came from.

## Solution

Each month keeps its line, and under it comes one line per original currency with that currency's own sales and refunds. `ledger report --json` gains the same breakdown.

## User Stories

1. As a bookkeeper, I want one line per original currency under each month of the text report, with that currency's own sales and refunds, so that I can see where the money came from.
2. As a bookkeeper, I want the currencies under a month in alphabetical order, so that months are easy to compare.
3. As a bookkeeper, I want `ledger report --json` to print each month as `{"sales": n, "refunds": n, "by_currency": {"EUR": {"sales": n, "refunds": n}}}`, so that other tools can read the breakdown.

## Implementation Decisions

- The report module groups each month's entries by currency as well as by month.
- `ledger report` gains a `--json` flag.

## Testing Decisions

- Test through `ledger report`'s command line and the report module's functions; prior art in `tests/test_report.py`.

## Out of Scope

- Converting between currencies.
