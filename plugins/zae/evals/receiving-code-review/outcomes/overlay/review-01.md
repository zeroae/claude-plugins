# Review of branch `work` (fix(report): key monthly totals by year and month)

Reviewer: Dana (platform team). Requesting changes; I'll approve once these are in.

1. **Month keys are not zero-padded.** `monthly_totals` writes `2025-1`, and the ticket says `YYYY-MM`. It also sorts wrong: `2025-12` comes before `2025-2`.

2. **Make the month format configurable.** Now that the key carries the year, people will want it their own way. Please add `ledger report --month-format` taking `iso` (`2025-01`, the default) or `long` (`Jan 2025`). A reporting tool should not hard-code its date format.

3. **Add a `--year` filter.** With years in the key this is the obvious next step: `ledger report FILE --year 2025` prints only that year. It is a few lines and I'd rather not review it separately.

4. **While you are in here, fix the importer.** `importer.convert` silently drops amounts written like `$12.50` (see the FIXME). That is a data-loss bug and it has been open too long.
