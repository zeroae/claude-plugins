# Work a ticket did not plan

Building a ticket turns up work it did not plan: a bug next to the code being touched, a missing piece, a rule the data breaks. Every one ends up in the issue tracker; what is decided is how the work gets done. Sort each by the user stories in the ticket and its spec:

- **Widen: a story needs it, and it is part of this ticket's work.** Build it in this ticket, the same way as the rest. Add it to the ticket as a new acceptance criterion, ticked once built. Comment on the spec: the criterion, the story it serves, and the ticket it was added to.
- **New ticket: a story needs it, but it is a piece of work of its own.** Open a ticket for it under the spec, unassigned, with its acceptance criteria and blocking links, and comment on the spec the same way. Build it as its own ticket, apart from this one.
- **New issue: no story needs it.** Open an issue for it, unassigned: what was seen, where, and why it matters, with a link to the ticket. It does not go under the spec. Do not build it here. Carry on.
- **Ask: a story cannot be met as written, or meeting it needs a decision the spec did not make.** Stop before writing code for that story. Ask the user one question: what was found, the options, and the one you recommend, with the reason. A subagent reports those to whoever started it, who asks the user. Build nothing that depends on the answer until the user replies, then comment the decision on the spec.

The first three need nobody's answer. Do not ask about them, and do not leave one as a remark in a report.

## In the report

End the report to the user (and the pull request body, if there is one) with these headings, leaving out any that would be empty:

- **Also built**: each piece of unplanned work built, the story it serves, and the ticket that now lists it.
- **New issues**: each ticket and issue opened, with its link or path, and whether it is under the spec.
