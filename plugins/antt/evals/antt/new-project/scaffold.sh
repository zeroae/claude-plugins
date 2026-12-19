#!/usr/bin/env bash
# An empty repository: no project file, no checkout of AnTT anywhere near.
set -e
git init -q -b main .
printf '# sums\n\nSmall proofs about sums of lists.\n' > README.md
git add -A && git -c user.email=t@example.com -c user.name=T commit -qm "start"
