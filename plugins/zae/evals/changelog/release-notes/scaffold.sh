#!/usr/bin/env bash
set -euo pipefail
bash "$(dirname "$0")/../../_fixtures/scaffold.sh" "$(dirname "$0")"
git tag v0.1.0
c() { git commit -q --allow-empty -m "$1"; }
c "feat(report): The report has one line for each month of each year (#21)

January 2026 was added to January 2025. Each month of each year now has its own line.

Evidence: 4 tests, each seen failing first.

Milestone: Reports that can be filed"
c "fix(report): A month with no entries prints nothing and exits 0 (#22)

Closes #19

Asking for a month with no entries printed a stack trace. It now prints nothing.

Evidence: 1 test."
c "feat(cli)!: The report takes the month as --month YYYY-MM (#23)

The month was a bare number, which could not tell two years apart. Scripts that pass \`--month 1\` must pass \`--month 2026-01\`.

Evidence: 2 tests."
c "tidy up"
c "chore(ci): The tests run on Python 3.13 (#24)"
