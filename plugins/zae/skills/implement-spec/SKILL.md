---
name: implement-spec
description: "Build the tickets of a spec on one integration branch."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you, by zae's SessionStart context or the repo's `docs/agents/issue-tracker.md`. If neither names one, ask the user where issues live.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, prototype branches, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Assign the spec to whoever drives the work (you, as the tracker doc's assign operation does it). When the spec names a branch ("Branch: ..."), that is the integration branch: `to-spec` handed it on with the effort's proposals (glossary terms, Proposed ADRs) and its draft pull request. Fetch it and build on it. It may already hold tickets that `implement` landed one at a time, still open in the tracker: check each ticket against the branch's commits and code, and do not build again what is there. When that is every ticket, go straight to step 7. Otherwise the integration branch is `spec/<spec number or slug>`: use it if it exists, here or on the remote, or create it from the default branch. Add `Branch: <branch>` near the top of the spec, so any later run on this spec finds it.

4. Claim each ticket before its implementer starts: assign it to whoever drives the work. A ticket someone else is assigned to is taken: leave it, and say so in your report. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - reads any prototype branch the ticket or spec names before writing code, and builds the parts to keep as the prototype settled them (building one differently is a decision the spec did not make: it reports it, as the rule below says);
   - uses `zae:tdd` to build the ticket, testing at the public interface the ticket's acceptance criteria name without stopping to confirm the seams;
   - sorts any work the ticket did not plan by the rule below, and reports what it built and what issues it opened;
   - merges the integration branch tip into its own branch before reporting done

   Give each implementer the absolute path of the rule's file (below) in its brief, to read before it builds.

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**. Then push the integration branch and open or update the draft pull request (below).

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. Once all tickets are complete, **accept the spec's ADRs**: for each one listed under "Decisions it puts into practice", a subagent checks that the code now does what the ADR decided, sets its `Status:` to `Accepted`, and commits to the integration branch. Leave every other Proposed ADR alone: a later spec builds it. Where the code does something else, do not flip it: that is the "ask" case below.

   Then use `zae:review` on the integration branch. It fixes what it finds and reviews the fixes, round after round, without asking; each round's fixes go to one fresh **implementer subagent**.

8. If a draft PR exists, push the review fixes, rewrite its body (keeping the closing references), comment the review's reports on it, and only then mark it ready for review. Then use `zae:full-stop`, which watches it through CI and review bots and stops when it is ready to merge; when the user said "full send", use `zae:full-send` instead, which goes on to merge. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch. End the PR body and your report with the **Also built** and **New issues** headings the rule's file describes.

9. Clean up all **implementer subagent** worktrees.

## The draft pull request

When the repo has a GitHub remote (`gh repo view` answers), the spec's progress shows as a draft pull request, whatever the issue tracker is:

- **After the first ticket is merged** into the integration branch, push it. When the spec named its branch, the branch's draft pull request already exists: open no other, and give it the title and body described next, keeping its closing references. Otherwise open a draft pull request into the default branch, assigned to whoever drives the work (`gh pr create --draft --assignee @me`), and add its number to the spec's `Branch:` line. Its title names the spec; its body lists the spec's tickets as a checklist, with the merged one ticked, and closing references to the spec and tickets when they are GitHub issues. Request no reviewers.
- **After each later merge**, push the integration branch and tick that ticket in the body.
- **Red checks do not stop the run.** CI runs on every push; keep building the frontier. The checks are looked at once every ticket is in (steps 7 and 8).

Without a GitHub remote, there is no pull request: report the integration branch instead.

## Work the tickets did not plan

Read `../../references/unplanned-work.md` from this skill's directory (use its absolute path) before the first implementer starts: it is the rule for sorting every piece of work a ticket did not plan, and it names the headings your report ends with. In a spec's run:

- **A new ticket joins the task graph.** Build it in this run once it is on the frontier.
- **An implementer reports an "ask" to you**, and you ask the user. Hold the tickets that depend on the answer, and keep building the rest.
