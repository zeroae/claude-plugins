#!/usr/bin/env bash
# Branch `work` builds ticket 01 (per-currency lines) in its own layout; the
# #16 prototype the ticket names is on prototype/16-report-layout, off main.
# Left on `work`.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
bash "$here/../../_fixtures/prototype-16/add-branch.sh"
