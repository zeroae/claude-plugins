#!/usr/bin/env bash
# The ledger repo on a stand-in GitHub, with nothing built: the effort's
# proposals wait on wayfinder/12 (exploration/ copied on top), which spec #21
# holds with draft pull request #1. The checkout is left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
git checkout -q -b wayfinder/12
cp -R "$here/exploration/." .
git add -A
git commit -q -m "Proposals for bank statements and tracing"
git push -q -u origin wayfinder/12
git checkout -q main
: > .git/github.log
