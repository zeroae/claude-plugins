#!/usr/bin/env bash
# The ledger repo on a stand-in GitHub, with the map's exploration branch
# wayfinder/12 already pushed: it holds ADR-0007-001 from an earlier ticket
# (exploration/ copied on top). Ticket #16's prototype is on its own branch. The
# checkout is left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
git checkout -q -b wayfinder/12
cp -R "$here/exploration/." .
git add -A
git commit -q -m "Where do rates come from? A file (ADR-0007-001)"
git push -q -u origin wayfinder/12
git checkout -q main
bash "$here/../../_fixtures/prototype-16/add-branch.sh"
: > .git/github.log
