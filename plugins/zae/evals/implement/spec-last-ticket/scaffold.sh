#!/usr/bin/env bash
# The spec of implement-spec/spec-branch, with ticket 01 already landed on
# wayfinder/12 (landed/ copied on top of the proposals), so 02 is the last.
# The checkout is left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
git checkout -q -b wayfinder/12
cp -R "$here/exploration/." .
git add -A
git commit -q -m "Proposals for JSON output and a year filter"
cp -R "$here/landed/." .
git add -A
git commit -q -m "feat(report): ledger report --json prints months keyed YYYY-MM (01)"
git push -q -u origin wayfinder/12
git checkout -q main
: > .git/github.log
