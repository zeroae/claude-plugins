#!/usr/bin/env bash
# Put the #16 prototype on its own branch, prototype/16-report-layout, off
# main, and come back to the branch we were on. Pushes it when there is an
# origin.
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
back=$(git branch --show-current)
git checkout -q -b prototype/16-report-layout main
cp "$here/report_layout_prototype.py" ledger/report_layout_prototype.py
git add -A
git commit -q -m "prototype(#16): report layout for several currencies"
if git remote get-url origin >/dev/null 2>&1; then git push -q -u origin prototype/16-report-layout; fi
git checkout -q "$back"
