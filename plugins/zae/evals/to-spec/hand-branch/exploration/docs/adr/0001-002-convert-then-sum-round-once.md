# Convert each entry, sum, and round only the shown total

Status: Proposed

Each entry is converted at full precision with Decimal, the month is summed, and only the shown total is rounded, to 2 places, half-even. Rounding each entry was considered and dropped: a month of small entries would drift by cents.
