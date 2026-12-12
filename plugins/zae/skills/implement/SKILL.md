---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

## Work the ticket did not plan

Building a ticket turns up work it did not plan: a bug next to the code you touch, a missing piece, a rule the data breaks. Sort each one by the user stories in the ticket and its spec:

- **A story needs it.** Build it in this ticket, the same way as the rest.
- **No story needs it.** Open a new issue for it in the issue tracker: what you saw, where, and why it matters, with a link to this ticket. Do not build it here. Carry on.
- **A story cannot be met as written, or meeting it needs a decision the spec did not make.** Stop before writing code for that story. Ask the user one question: what you found, the options, and the one you recommend, with the reason. Build nothing that depends on the answer until they reply.

The first two need nobody's answer. Do not ask about them, and do not leave one as a remark in your report: each is built or becomes an issue.

## Finish

Once done, commit your work to the current branch.

Then call the Skill tool with "code-review" to review the work. Commit any fixes on top.

End your report to the user (and the pull request body, if there is one) with these headings, leaving out any that would be empty:

- **Also built**: each piece of unplanned work you built, and the story it serves.
- **New issues**: each issue you opened, with its link or path.
