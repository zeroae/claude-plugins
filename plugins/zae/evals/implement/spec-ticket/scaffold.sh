#!/usr/bin/env bash
# The spec of implement-spec/spec-branch, with nothing built yet: wayfinder/12
# holds the proposals ADR-0001-001 (this spec's) and ADR-0001-002 (a later
# spec's). The checkout is left on main.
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
