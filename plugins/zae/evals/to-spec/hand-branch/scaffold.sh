#!/usr/bin/env bash
# The ledger repo on a stand-in GitHub, with the map's exploration branch
# wayfinder/12 already pushed with the proposals: ADR-0001-001, ADR-0001-002 and
# the glossary (exploration/ copied on top). The checkout is left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
git checkout -q -b wayfinder/12
cp -R "$here/exploration/." .
git add -A
git commit -q -m "Proposals for multi-currency totals"
git push -q -u origin wayfinder/12
git checkout -q main
: > .git/github.log
