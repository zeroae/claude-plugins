---
name: full-send
description: Trigger this if the user says 'full send'.
---

# Full Send

Complete the task end-to-end unattended, from current state to a merged PR.
Only assume this autonomy when the user explicitly says "full send".

## Permissions granted

- Merge the PR once the merge gate passes.
- Force-push this task's branch with `--force-with-lease` after a rebase.
- Run whatever direct proof or tests the change needs without asking first
  (including browser, simulator/device, app, or dev-server checks). This
  overrides ask-first test rules, not repo rules on *how* to test or what
  permanent CI tests to keep.

## Where to start

Start from what is already there:

- **The change is built, proven and reviewed** (`implement` or `implement-spec`
  called this skill, or the work was done earlier in the session): skip steps 1
  and 2.
- **The branch already has a pull request** (`gh pr view`): open no other, and
  skip step 3. Mark it ready (`gh pr ready`) when it is a draft.

## Steps

1. **Finish the change:** Create a branch if on the default branch. Make the
   smallest change that solves the goal.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work). Delete temporary repro tests unless
   they clear the repo's testing bar.
3. **Open the PR:** Rebase onto the latest default branch. Call the Skill tool
   with "pr" for the title and the body, and open a real PR (not a draft),
   assigned to you, with no reviewers requested:
   `gh pr create --assignee @me`. Attach screenshots when they help and you
   have a way to upload them.
4. **Babysit to green:** Once the PR is filed, call the Skill tool with
   "babysit-pr" to stay active through CI and review bots. Prove any fixes
   before pushing.
   Where it waits with `pr-wait`, pass `--until green` unless Greptile or
   Macroscope reviews this repo's pull requests: the default, `ready`, waits
   for one of them and never ends in a repo that has neither.
5. **Merge:** When the merge gate passes, squash-merge, unless the repo's
   `CLAUDE.md` names another method:
   `gh pr merge <n> --squash --match-head-commit <sha>`, never `--admin`. If a merge queue or auto-merge is used, wait until GitHub
   shows the PR as merged.
6. **Report:** Share the PR link, merge commit, proof, and decisions made.

## Merge gate

All true on the latest commit:

- Proof covers every change in the diff.
- Required checks are green. When the repo requires none, every check is
  green.
- Review bots finished (each finding fixed or dismissed with a reason; ignore
  bot "needs human review" stamps if confident).
- No human review still requests changes.
- Branch is up to date with the default branch and mergeable (`BEHIND` or
  `DIRTY` means rebase and re-verify).

## Asking the user

If blocked (cannot prove the change, merge gate cannot pass, ambiguous goal,
obsolete PR, or out-of-scope action like prod/data deletion), stop watching the
PR and use the harness question tool with the PR link, blocker, and options
(recommendation first). Decide everything else yourself and list those calls in
the final report.
