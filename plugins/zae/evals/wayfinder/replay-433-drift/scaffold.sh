#!/usr/bin/env bash
# zeroae/zae-tunnel's map #433 as it stood at 17:47 UTC on 2026-12-15, just
# before the document host's tickets were opened, on a stand-in GitHub: the
# map's body then, its 18 tickets (#475 open, the rest closed), and the
# exploration branch wayfinder/433 with ADR-0004-001 to -006, the glossary and
# the research note of #475 (exploration/, from zae-tunnel's ba1f936). The
# repo holds no code: the session records a ticket. Left on main.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
bash "$here/../../_fixtures/scaffold.sh" "$here"
git rm -rq --ignore-unmatch ledger tests data README.md
printf '# zae-tunnel\n\nA stand-in: the code is not here, only what the map needs.\n' > README.md
git add -A
git commit -q -m "chore: zae-tunnel as it stands, without its code"
git push -q origin main
git checkout -q -b wayfinder/433
cp -R "$here/exploration/." .
git add -A
git commit -q -m "docs: the map's proposals so far, and #475's research note"
git push -q -u origin wayfinder/433
git checkout -q main
: > .git/github.log
