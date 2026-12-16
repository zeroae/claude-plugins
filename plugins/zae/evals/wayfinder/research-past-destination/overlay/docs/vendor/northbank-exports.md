# Northbank exports

What Northbank's online banking lets a customer download. Copied from the bank's help pages, 2026-11.

## Reference rates

`rates-<year>.csv`, one file per year, updated each business day at 16:00 CET. No rows for weekends or bank holidays.

    Date;Ccy;Mid
    02.01.2026;USD;1,0342
    02.01.2026;GBP;0,8291

- Separator `;`, decimal comma, dates `DD.MM.YYYY`.
- `Mid` is how many units of `Ccy` one euro buys (EUR is the base, and has no row).

## Account statements

`statement-<account>-<from>-<to>.csv`, for any account, current or savings.

    Date,Amount,Ccy,Description
    2026-01-14,120.00,EUR,Card payment ACME GmbH
    2026-01-20,-20.00,EUR,Refund ACME GmbH

- Separator `,`, decimal point, dates ISO.
- `Ccy` is the account's currency, on every row. A negative amount is money out.
