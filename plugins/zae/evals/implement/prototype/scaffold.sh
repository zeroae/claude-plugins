#!/usr/bin/env bash
# The ledger with ticket 01 of the currency-breakdown spec, and the #16
# prototype on its own branch, prototype/16-report-layout. Left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
bash "$here/../../_fixtures/prototype-16/add-branch.sh"
