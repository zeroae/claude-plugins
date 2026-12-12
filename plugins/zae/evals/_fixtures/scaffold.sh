#!/usr/bin/env bash
# Build a case's workspace: the ledger sample repo, then the case's own
# overlay/ on top, committed as one git repo. A case's scaffold.sh runs
#   bash "$(dirname "$0")/../../_fixtures/scaffold.sh" "$(dirname "$0")"
set -euo pipefail
case_dir=$1
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cp -R "$here/ledger/." .
if [ -d "$case_dir/overlay" ]; then cp -R "$case_dir/overlay/." .; fi
git init -q -b main
git config user.name "Eval Owner"
git config user.email "owner@example.com"
git add -A
git commit -q -m "chore: ledger as it stands"
