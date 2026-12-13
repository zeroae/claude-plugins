---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Claim the ticket before any work: assign it to whoever drives the work (you, as the tracker doc's assign operation does it). If someone else is already assigned, the ticket is taken: stop and tell the user.

When the ticket or its spec names a prototype's branch, read the branch before writing code (`git fetch`, then `git diff <default branch>...<prototype branch>`). Build the parts to keep as the prototype settled them, rewritten properly for production, and leave its scaffolding behind. Building a part to keep differently is a decision the spec did not make: ask, as below.

## Where the work lands

Settle the branch before writing code. The default branch is never committed to or pushed: work reaches it only by a merge the user makes. There are pull requests when `gh repo view` answers; ask it, rather than reading the remote's URL.

**A ticket lands where its spec lands.** A spec has one branch and one pull request into the default branch, and all its tickets land there. So:

1. **Find the spec's branch.** The spec's `Branch:` line names it, with its draft pull request. With no such line, look for a branch called `spec/<spec number or slug>`, here and on the remote. When that is missing too, no ticket of this spec has landed yet: create it from the default branch, and add `Branch: <branch>` near the top of the spec, so the next ticket finds it. When the tracker is files in the repo, the spec's branch has the current state of its tickets; read them there.
2. **Build on a short-lived branch of your own**, made from the tip of the spec's branch (`git fetch` first). Never push it and never open a pull request from it.
3. **Land it** once the ticket is built and the full suite passes: merge the tip of the spec's branch into yours, run the suite again if that brought anything in, and put the result on the spec's branch with `git push origin HEAD:<spec's branch>`. When the push is refused, another ticket landed first: fetch, merge, test and push again. Without a remote, merge your branch into the spec's branch locally.
4. **Show it in the spec's draft pull request**, when there are pull requests. If the spec has none yet, open it (`gh pr create --draft --assignee @me`, no reviewers): its title names the spec, its body lists the spec's tickets as a checklist, with closing references to the spec and its tickets when they are GitHub issues. Add its number to the spec's `Branch:` line. Then tick this ticket in the body, keeping the rest. On a tracker of local files, tick the ticket's criteria and mark it resolved.

**A ticket with no spec** (a triaged bug, say) gets its own branch from the default branch, or the one you are on if it was made for this ticket. Push that branch when there is a remote, and open its pull request, assigned to whoever drives the work, with no reviewers. Without pull requests, report the branch.

## Build

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

## Work the ticket did not plan

Building a ticket turns up work it did not plan: a bug next to the code you touch, a missing piece, a rule the data breaks. Every one ends up in the issue tracker; what you decide is how the work gets done. Sort each by the user stories in the ticket and its spec:

- **Widen: a story needs it, and it is part of this ticket's work.** Build it here, the same way as the rest. Add it to the ticket as a new acceptance criterion, ticked once built. Comment on the spec: the criterion, the story it serves, and the ticket it was added to.
- **New ticket: a story needs it, but it is a piece of work of its own.** Open a ticket for it under the spec, unassigned, with its acceptance criteria, and comment on the spec the same way. Do not build it here; it gets its own run.
- **New issue: no story needs it.** Open an issue for it, unassigned: what you saw, where, and why it matters, with a link to this ticket. It does not go under the spec. Do not build it here. Carry on.
- **Ask: a story cannot be met as written, or meeting it needs a decision the spec did not make.** Stop before writing code for that story. Ask the user one question: what you found, the options, and the one you recommend, with the reason. Build nothing that depends on the answer until they reply, then comment the decision on the spec.

The first three need nobody's answer. Do not ask about them, and do not leave one as a remark in your report.

## Finish

Commit your work and land it (above). What comes next depends on what is left of the spec. Count every ticket under it, including any opened while building.

**Other tickets are left.** Stop here. The spec's pull request stays a draft, and is reviewed as a whole when its last ticket lands. Report which tickets are left, and which can start now.

**This was the spec's last ticket, or the ticket has no spec.** Finish the pull request:

1. **Accept its ADRs.** For each ADR the spec lists under "Decisions it puts into practice" (or the ticket names), check that the code now does what the ADR decided, then set its `Status:` to `Accepted` and commit. Leave every other Proposed ADR alone: a later spec builds it. Where the code does something else, do not flip it: that is the "ask" case above.
2. Call the Skill tool with "review", on the whole branch against the default branch. It fixes what it finds and reviews the fixes, round after round, without asking.
3. Push the branch the work is on. With a pull request, open it if it is not open yet, rewrite its body (keeping the closing references), comment the review's report on it, and only then mark it ready (`gh pr ready`). Do not merge it.

End your report to the user (and the pull request body, if there is one) with these headings, leaving out any that would be empty:

- **Also built**: each piece of unplanned work you built, the story it serves, and the ticket that now lists it.
- **New issues**: each ticket and issue you opened, with its link or path, and whether it is under the spec.
