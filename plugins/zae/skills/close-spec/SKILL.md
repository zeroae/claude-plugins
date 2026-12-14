---
name: close-spec
description: "Check that a built spec's user stories work in the real app, write the evidence on the spec, and close it on sign-off."
disable-model-invocation: true
---

You have been given a spec whose tickets are merged. A merged ticket shows the code was written and reviewed. It does not show that the user stories work. This skill gets that **evidence**, story by story, and closes the spec only when the owner signs off.

The issue tracker is described in the SessionStart context zae's hook adds, or in `docs/agents/issue-tracker.md`.

## Steps

1. **Read the spec and what changed while it was built.** List its user stories. Then read its comments: a criterion added to a ticket, a ticket added under the spec, and a decision the owner made are each recorded there, and each is checked like a story. If a ticket under the spec is still open or its work is not on the default branch, stop and say which: the spec is not ready to close.

2. **Get evidence for each story, on the default branch as it is now.** Evidence is the story working in the real app, in this order of preference:
   - **A command run.** Run the app the way the story's person would and keep the command and what it printed. Make the input the story needs when the repo has none.
   - **A screenshot**, for a story about what a screen shows. Take it, and look at it. `gh` alone cannot attach a picture to a comment, so put it on the spec the way the project's rules say pictures are attached. When the project has no such rule, the table says what the picture shows, and your last message gives the file's path so the owner can open it.
   - **A test that exercises the story**, run now and named, when the app cannot be run here. Say that the app was not run.

   Reading the code is not evidence, and neither is a ticket being closed or a test suite being green. A story has one of three results: **works**, **fails** (the evidence shows it does not do what the story says), or **not shown** (no evidence could be got; say why).

3. **Check the spec's ADRs.** Each ADR the spec lists under the decisions it puts into practice must read `Status: Accepted`. One that is still Proposed is a row in the table, with the result "fails".

4. **Write the table on the spec**, as one comment:

   ```markdown
   ## Evidence

   | Story | Result | Evidence |
   |---|---|---|
   | 1. <the story, shortened> | works | `<command>` printed `<the line that shows it>` |
   | 2. ... | fails | `<command>` printed `<what it printed>`; the story says `<what it should>` |
   ```

   Write it in plain language, to `unslop`'s rules.

5. **A row that fails becomes a ticket.** Open one ticket for each failing story or ADR, under the spec and in its milestone, unassigned: the story, the evidence, and what the story says should happen. Do not fix it here. The spec stays open, and you report that it cannot be closed yet. A story that is "not shown" does not become a ticket: it goes to the owner in the next step.

6. **Ask for sign-off, and wait.** When no story fails, ask whoever started the session (the owner, or an agent driving the work for them) one question that stands alone: the spec's name, the table, any story not shown, and "Close this spec?". Sign-off is the owner's decision: mark the question "for the owner", and never sign off yourself. An agent caller takes it to the owner. Sign-off given in advance ("close it if every story works") counts only when every story works; with a story not shown, ask.

7. **On sign-off, close the spec**, with a comment naming who signed off.

8. **When that was the milestone's last open spec, close the milestone.** Then list the `prototype/` branches its specs and tickets name and offer to delete them. Delete none without a yes.
