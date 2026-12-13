# Spec: each month broken down by currency in `ledger report`

Status: ready-for-agent

## Decisions it puts into practice

- Prototype `prototype/16-report-layout` (wayfinder #16, how the report shows several currencies). Keep the text layout exactly as the prototype prints it: the month's line and the lines under it, their wording and their order. Its hard-coded sample data is scaffolding.

## User stories

1. As a bookkeeper, I want one line per original currency under each month of `ledger report`, with that currency's own sales and refunds, so that I can see where the money came from.

## Tickets

- issues/01-per-currency-lines.md
