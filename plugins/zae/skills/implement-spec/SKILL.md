---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you, by zae's SessionStart context or the repo's `docs/agents/issue-tracker.md`. If neither names one, ask the user where issues live.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - sorts any work the ticket did not plan by the rule below, and reports what it built and what issues it opened;
   - merges the integration branch tip into its own branch before reporting done

   Give each implementer the rule below, word for word, in its brief.

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**.

8. If a draft PR exists, rewrite its body (keeping the closing references), comment the code review's reports on it and mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch. End the PR body and your report with the **Also built** and **New issues** headings below.

9. Clean up all **implementer subagent** worktrees.

## Work the tickets did not plan

Building a ticket turns up work it did not plan: a bug next to the code being touched, a missing piece, a rule the data breaks. Sort each one by the user stories in the spec and its tickets:

- **A story needs it.** Build it in this ticket, the same way as the rest.
- **No story needs it.** Open a new issue for it in the issue tracker: what you saw, where, and why it matters, with a link to the ticket. Do not build it here. Carry on.
- **A story cannot be met as written, or meeting it needs a decision the spec did not make.** Stop before writing code for that story. An implementer reports it to you instead of asking the user. You ask the user one question: what was found, the options, and the one you recommend, with the reason. Hold the tickets that depend on the answer, and keep building the rest.

The first two need nobody's answer. Do not ask about them, and do not leave one as a remark in a report: each is built or becomes an issue.

End your report to the user (and the pull request body, if there is one) with these headings, leaving out any that would be empty:

- **Also built**: each piece of unplanned work built, and the story it serves.
- **New issues**: each issue opened, with its link or path.
