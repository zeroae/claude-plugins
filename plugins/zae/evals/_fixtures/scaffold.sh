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

# A case with a branch/ folder gets the work to review: branch `work` off
# main, with branch/ copied on top and committed with the message in
# branch-commit.
if [ -d "$case_dir/branch" ]; then
  git checkout -q -b work
  cp -R "$case_dir/branch/." .
  git add -A
  git commit -q -F "$case_dir/branch-commit"
fi

# A case with a `with-github` file gets a stand-in GitHub: an `origin` whose
# github.com URL git rewrites to a local bare repo, and a fake `gh` in
# .git/fakebin (put it first on PATH). Pushes and gh calls go, in order, to
# .git/github.log.
if [ -f "$case_dir/with-github" ]; then
  ws=$(pwd); bare="$ws/.git/origin.git"; log="$ws/.git/github.log"
  git init -q --bare "$bare"
  cat > "$bare/hooks/post-receive" <<HOOK
#!/usr/bin/env bash
while read -r old new ref; do echo "\$(date +%s.%N) push \$ref \${new:0:7}" >> "$log"; done
HOOK
  chmod +x "$bare/hooks/post-receive"
  git remote add origin https://github.com/eval-owner/ledger.git
  git config "url.$bare.insteadOf" https://github.com/eval-owner/ledger.git
  git push -q origin main
  : > "$log"
  mkdir -p .git/fakebin
  cat > .git/fakebin/gh <<FAKE
#!/usr/bin/env bash
echo "\$(date +%s.%N) gh \$*" >> "$log"
case "\$1 \$2" in
  "pr create") echo "https://github.com/eval-owner/ledger/pull/1" ;;
  "pr view") echo '{"number":1,"url":"https://github.com/eval-owner/ledger/pull/1","state":"OPEN","isDraft":true,"title":"","body":""}' ;;
  "pr checks") echo "no checks reported on the 'pr' branch" ;;
  "repo view") echo '{"nameWithOwner":"eval-owner/ledger","url":"https://github.com/eval-owner/ledger"}' ;;
  "auth status") echo "Logged in to github.com account eval-owner" ;;
  "api user") echo '{"login":"eval-owner"}' ;;
esac
exit 0
FAKE
  chmod +x .git/fakebin/gh
fi
