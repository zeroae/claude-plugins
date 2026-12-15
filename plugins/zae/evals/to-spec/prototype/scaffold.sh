#!/usr/bin/env bash
# The ledger on a stand-in GitHub, with the #16 prototype pushed on its own
# branch, prototype/16-report-layout. Left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
bash "$here/../../_fixtures/prototype-16/add-branch.sh"
: > .git/github.log
