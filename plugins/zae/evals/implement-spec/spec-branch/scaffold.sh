#!/usr/bin/env bash
# The two-ticket spec of implement-spec/draft-pr on a stand-in GitHub, with
# wayfinder/12 already pushed with the proposal ADR-0001-001, the branch
# the spec names (exploration/ copied on top). The checkout is left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
git checkout -q -b wayfinder/12
cp -R "$here/exploration/." .
git add -A
git commit -q -m "Proposals for JSON output and a year filter"
git push -q -u origin wayfinder/12
git checkout -q main
: > .git/github.log
