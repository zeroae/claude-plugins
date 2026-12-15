---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Claim the ticket before any work: assign it to whoever drives the work (you, as the tracker doc's assign operation does it). If someone else is already assigned, the ticket is taken: stop and tell the user.

When the ticket's spec names a `Branch:`, build on that branch and push it when done.

Otherwise, when the repo has a GitHub remote (`gh repo view` answers) and you are on the default branch, start a branch for the ticket before any work.

When the ticket or its spec names a prototype's branch, read the branch before writing code (`git fetch`, then `git diff <default branch>...<prototype branch>`). Build the parts to keep as the prototype settled them, rewritten properly for production, and leave its scaffolding behind. Building a part to keep differently is a decision the spec did not make: ask, as below.

Use `zae:tdd` where possible. The seams were agreed when the ticket was written: test at the public interface its acceptance criteria name, and do not stop to confirm them with the user.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

## Work the ticket did not plan

Before you build, read `../../references/unplanned-work.md` from this skill's directory (use its absolute path), and sort every piece of work the ticket did not plan by it. A new ticket gets its own run: open it, and leave it unbuilt here.

## Finish

Once done, commit your work to the current branch.

Then use `zae:review` to review the work. It fixes what it finds and reviews the fixes, round after round, without asking.

Then, when the repo has a GitHub remote and the work is not on a spec's branch, use `zae:full-stop`: it opens the pull request, watches it through CI and review bots, and stops when it is ready to merge. When the user said "full send", use `zae:full-send` instead, which goes on to merge. On a spec's branch, the spec's draft pull request carries the work and `implement-spec` finishes it.

If you open a pull request, assign it to whoever drives the work and request no reviewers.

End your report to the user (and the pull request body, if there is one) with the **Also built** and **New issues** headings, as `unplanned-work.md` describes them.
