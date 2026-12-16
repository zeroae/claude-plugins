---
name: wayfinder
description: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.
disable-model-invocation: true
---

A loose idea has arrived, too big for one agent session, and wrapped in fog: the way from here to the **destination** isn't visible yet. Wayfinding is about finding that way, not charging at the destination. This skill charts the way as a **shared map** on the repo's issue tracker, then works its **decision tickets** (questions whose resolution is a decision, not slices of a build to execute) one at a time until the route is clear.

The destination varies per effort, and naming it is the first act of charting: it shapes every ticket. It is an outcome: what someone can do once the way is clear and built, or the decision that is locked, or the change made in place, like a data-structure migration. How many specs it becomes is `zae:to-spec`'s call, made when the map is done: it cuts the destination into deliverable units. The map names the outcome alone. The map is domain-agnostic: engineering work, course content, whatever fits the shape.

## Plan, don't do

Wayfinder is **planning** by default: each ticket resolves a decision, and the map is done when the way is clear, with nothing left to decide before someone goes and does the thing. The pull to just do the work is usually the signal you've reached the edge of the map and it's time to hand off. An effort can override this in its **Notes**, carrying execution into the map itself, but absent that, produce decisions, not deliverables.

## Refer by name

Every map and ticket is an issue, so it has a **name**: its title. In everything the human reads (narration, the map's Decisions-so-far), refer to it by that name, never by a bare id, number, or slug. A wall of `#42, #43, #44` is illegible; names read at a glance. The id and URL don't vanish; a name wraps its link, but they ride _inside_ the name, never stand in for it.

## The Map

The map is a single issue on this repo's issue tracker, labelled `wayfinder:map`, the canonical artifact. Its tickets are child issues of the map.

The map is an **index**, not a store. It lists the decisions made and points at the tickets that hold their detail; a decision lives in exactly one place, its ticket, so the map never restates it, only gists it and links.

**Where the map, its child tickets, blocking, and frontier queries physically live is tracker-specific.** The issue tracker should have been provided to you, by zae's SessionStart context or the repo's `docs/agents/issue-tracker.md`. Consult the tracker doc's "Wayfinding operations" section for how _this_ repo expresses them. If no tracker has been provided, default to the local-markdown tracker.

### The map body

The whole map at low resolution, loaded once per session. Open tickets are **not** listed: they are open child issues, found by query.

```markdown
## Destination

<what reaching the end of this map looks like: the outcome, decision, or change this effort is finding its way to, in one or two lines with no count of specs; every session orients to it before choosing a ticket.>

## Notes

Exploration branch: `wayfinder/<map number>`, draft pull request <link>

Origin: <the issue or conversation the idea came from>, which asked: "<its ask, word for word>"

Charted with <n> tickets.

<domain; skills every session should consult; standing preferences for this effort; what only the owner may decide, which always includes the destination>

## Decisions so far

<!-- the index: one line per closed ticket, enough to judge relevance, then zoom the link for the detail the ticket holds -->

- [<closed ticket title>](link): <one-line gist of the answer>

## Not yet specified

<!-- see "Fog of war": in-scope fog you can't ticket yet; graduates as the frontier advances -->

## Out of scope

<!-- see "Out of scope": work ruled beyond the destination; closed, never graduates -->
```

### Tickets

Each ticket is a **child issue** of the map; the tracker's issue id is its identity. Its body is the question, sized to one 100K token agent session:

```markdown
## Question

<the decision or investigation this ticket resolves>

Serves: <the words of the Destination this decision moves toward>
Found on: <the ticket whose answer turned it up, or "charting">
```

A ticket that cannot quote the Destination in its **Serves** line is past it: see [Out of scope](#out-of-scope).

Each ticket carries a `wayfinder:<type>` label, one of `research`, `prototype`, `grilling`, `task` (see [Ticket Types](#ticket-types)). `wayfinder:` labels are the only labels a map and its tickets carry, never a triage label like `ready-for-agent`: they are decisions, not implementation work.

A session **claims** a ticket by assigning it to the dev driving the map, **first**, before any work, so concurrent sessions skip it. That assignee _is_ the claim: an open, unassigned ticket is unclaimed.

Blocking uses the tracker's **native** dependency relationship: essential because it renders the frontier _visually_ in the tracker's own UI, so the human sees what's takeable without opening the map. Only a tracker that lacks native blocking falls back to a body convention. A ticket is **unblocked** when every ticket blocking it is closed; the **frontier** is the open, unblocked, unclaimed children, the edge of the known.

Blocking changes while the map is worked, not only when tickets are created. When an open ticket's work grows to cover a fact that another open ticket waits on, that other ticket is now blocked by it: add the link then.

The answer isn't part of the body; it's recorded on resolution (see [Work through the map](#work-through-the-map)). Assets created while resolving a ticket are linked from the issue, not pasted in.

## The exploration branch

Glossary terms, ADRs and research notes a map produces are **proposals**: nothing is built yet, and the effort may be dropped. They never go straight onto the default branch. Each map has one **exploration branch**, `wayfinder/<map number>`, with a draft pull request from it, assigned to whoever drives the map (the tracker doc's exploration branch operation). Every session commits its proposals there and pushes:

- **Glossary terms** and **ADRs**, from grilling. ADRs are written `Status: Proposed` and named by the map's milestone (domain-modeling's ADR format).
- **Research notes**, from research tickets.

Prototypes stay throwaway and never go on it: each has its own `prototype/` branch. Other sessions push to the exploration branch too: pull with rebase before you push, and push again if it is refused.

The branch is not merged by wayfinder. It reaches the default branch with the first spec built from the map, so the proposals land with code that uses them. A map dropped before then has its draft pull request closed unmerged, and nothing reaches the default branch. On a tracker with no pull requests, keep the branch alone.

## Ticket Types

Every ticket is either **HITL** (human in the loop, worked _with_ a human, or with whoever answers for them: see [Who answers](#who-answers)) or **AFK**, driven by the agent alone. A HITL ticket only resolves through that exchange; the agent working the ticket never stands in for the other side of it (a grilling agent that answers its own questions has broken this).

- **Research** (AFK): Reading documentation, third-party APIs, or local resources like knowledge bases to surface a fact a decision waits on. Resolved by a subagent that uses `zae:research`. Use when knowledge outside the current working directory is required.
- **Prototype** (HITL): Use `zae:prototype`. The prototype goes on its own branch, `prototype/<ticket number>-<slug>`, never on the exploration branch; the resolution records the verdict, the parts to keep, and the branch, and the map's gist names the branch. Use when "how should it look" or "how should it behave" is the key question.
- **Grilling** (HITL): Conversation. The default case. Always use `zae:grilling` and `zae:domain-modeling`.
- **Task** (HITL or AFK): Manual work that must happen before a _decision_ can be made: nothing to decide, prototype, or research, but the discussion is blocked until it's done. Signing up for a service so its API can be judged, provisioning access, moving data so its shape can be seen. This is the one type that _does_ rather than decides, and it earns its place by unblocking a decision, not by delivering the destination. The agent drives it alone where it can (AFK); otherwise it hands the human a precise checklist (HITL). Resolved when the work is done; the answer records what was done and any resulting facts (credentials location, new URLs, row counts) later tickets depend on.

## Who answers

The **caller** is whoever started the session: the human, or an agent driving the map for them (a parent session, another thread, a remote task). The caller answers a HITL ticket's questions. However the caller presses, a ticket closes on their answers, never on yours.

- **Ask your caller.** With a human in the session, ask with the harness's question tool; on a host with none, the questions are the end of your final message, in full, since the caller may see only that message. Started by an agent, put the questions in your reply and stop there until the answers arrive.
- **Make each question stand alone.** The caller may not have seen the rest of the session. Each question names the ticket, lists the options in words that need no earlier context, and gives your recommendation with its reason.
- **Keep the owner's decisions for the owner.** The map's Notes list what only the owner may decide. Mark each question that falls under them "for the owner", and no other question. An agent caller takes those to the owner; it does not answer them, and you do not take its answer for the owner's.

## Fog of war

The map is _deliberately_ incomplete: don't chart what you can't yet see. Beyond the live tickets lies the **fog of war**: the dim view of decisions and investigations you can tell are coming but can't yet pin down, because they hang on questions still open. Resolving a ticket clears the fog ahead of it, graduating whatever's now specifiable into fresh tickets, one at a time, until the way to the destination is clear and no tickets remain.

The map's **Not yet specified** section is where that dim view is written down: the suspected question, the area to revisit later. It's the undiscovered frontier _toward_ the destination: everything here is in scope, just not sharp enough to ticket. Write as loosely or as fully as the view allows; it doubles as a signpost for collaborators reading where the effort is headed.

**Fog or ticket?** The test is whether you can state the question precisely now, _not_ whether you can answer it now.

- **Ticket when** the question is already sharp, even if it's blocked and you can't act on it yet.
- **Not yet specified when** you can't yet phrase it that sharply. Don't pre-slice the fog into ticket-sized pieces: it's coarser than a ticket, and one patch may graduate into several tickets, or none, once the frontier reaches it.

**Not yet specified** excludes what's already decided (Decisions so far), what's already a live ticket, and what's out of scope (the next section).

## Out of scope

Fog only ever gathers _toward_ the destination. The destination fixes the scope, so work beyond it is **out of scope**: it isn't fog, and it doesn't belong in **Not yet specified**. It gets its own **Out of scope** section on the map: work you've consciously ruled out of _this_ effort. Scope, not sharpness, lands it here.

Out-of-scope work never graduates (the frontier stops at the destination), so it returns only if the destination is redrawn, and then as a fresh effort, not a resumption.

**When an answer shows work past the destination.** A resolution can turn up something worth having that the destination does not ask for: a second use, another kind of user, a part that would let more of the idea ship. The destination is the owner's, so the session asks one question, marked for the owner: redraw this map's destination to take the work in, or keep the destination and leave the work for an issue or a map of its own. Say what the work is, what goes wrong without it, and what in the answer showed it, in words that need no earlier context. Give your recommendation and what each costs: what the new work would add to this map, in tickets you can already see. Record the ticket's own answer first, then end the session's final message with this question, in full. Until the owner answers, the work is out of scope: it gets no ticket, and the map's Destination stays as it is. When the owner redraws it, write the new Destination and add a line to the Notes: `Destination redrawn by the owner, <date>: <what changed>.` A Destination is changed on the owner's answer only. Its unit count stays `zae:to-spec`'s either way, so the question is about the outcome, never about adding a spec to the map. A Destination charted before this rule may name a count of specs: leave its words as they are, since rewording it is the owner's call too, and ask the same question.

Ruling something out of scope is a scoping act, not a step on the route. When a ticket that already exists turns out to sit past the destination (mis-scoped in while charting, or exposed by a resolution), **close it** (a closed ticket is unambiguously off the frontier) and leave one line in the **Out of scope** section: the gist plus why it's out of scope, linking the closed ticket. It stays out of **Decisions so far**, which records the route actually walked; a scope boundary isn't a step on it.

## Drift

A map drifts when its tickets breed tickets and its Destination moves, one reasonable step at a time, until it no longer finds the way the origin asked for. `../../scripts/drift <map number>` (run from this skill's directory, by its absolute path; GitHub only) compares the map with the map as charted, and reports drift when its tickets reach twice the number at charting (or at the last check the owner answered), or when the Destination changed more often than the Notes record the owner redrawing it.

When it reports drift, the session asks the owner before it claims a ticket, one question marked for the owner, with its line and the Origin's ask beside the Destination as it now reads: go on with the map as it stands, redraw the Destination, or move part of the work to a map of its own. Give your recommendation. Record the answer in the Notes, `Drift checked at <n> tickets, <date>: <the answer>.`, and claim no ticket until it comes. On another tracker, count the same by hand.

## Invocation

Two modes. Either way, **never resolve more than one ticket per session**, with the exception of research tickets.

### Chart the map

User invokes with a loose idea.

1. **Name the destination.** Use `zae:grilling` and `zae:domain-modeling` to pin down what this map is finding its way to: the outcome, decision, or change. The destination fixes the scope, so it's settled first. When the idea joins parts that could ship apart, the question is which of them the outcome includes; how they split into specs is left to `zae:to-spec`. Write no glossary or ADR file yet: keep the terms and decisions in hand until the exploration branch exists (step 4), so they go there and ADRs get the milestone's number.
2. **Map the frontier.** Grill again, **breadth-first** this time: fan out across the whole space rather than deep on any one thread, surfacing the open decisions and the first steps takeable now. **If this surfaces no fog** (the way to the destination is already clear, the whole journey small enough for one session), you don't need a map. Stop and ask the user how they'd like to proceed.
3. **Open the effort's milestone, then create the map in it.** The milestone comes first. Its title is a short name for the effort: a few words, at most 40 characters, with no number or prefix. The destination, as a sentence, is the milestone's description, never its title (the tracker doc's milestone operation; on a tracker without milestones, the effort's folder stands for it). Then create the map (label `wayfinder:map`) in that milestone, assigned to whoever drives it (you, as the tracker doc's assign operation does it): Destination and Notes filled in, Decisions-so-far empty, the fog sketched into **Not yet specified**.
4. **Open the exploration branch** `wayfinder/<map number>` and its draft pull request (see [The exploration branch](#the-exploration-branch)). Its first commit holds the glossary terms and ADRs from steps 1 and 2; when there are none, it is an empty commit, since a pull request needs one. Then put the branch and the pull request's link in the map's Notes.
5. **Create the tickets you can specify now** as child issues of the map, in its milestone, unassigned (an assignee is a claim), each with **Serves** and `Found on: charting`, then write `Charted with <n> tickets.` in the map's Notes, and wire blocking edges in a **second pass** (issues need ids before they can reference each other). Write cross-references in that pass too, with real ids: a placeholder `#<n>` auto-links to an unrelated issue. Wiring sorts them into the frontier and the blocked; everything you can't yet specify stays in the fog: the **Not yet specified** section.
6. **Fire the research subagents.** For each `research` ticket you just created, spin up a subagent with a fresh context window that uses `zae:research` to resolve it in parallel. Each commits its notes to the exploration branch from a worktree of its own (`git worktree add`), pulls with rebase and pushes, and links the commit from the ticket.
7. Stop: charting is one session's work; it hand-resolves nothing.

### Work through the map

User invokes with a map (URL or number). A ticket is **optional**: without one, you pick the next decision, not the user.

1. Load the **map**: the low-res view, not every ticket body. On GitHub, run `../../scripts/drift <map number>`; when it reports drift, ask the owner as [Drift](#drift) says before going on.
2. Choose the ticket and **claim it** before any work. If the user named one, assign it to yourself. Otherwise, on GitHub, run `../../scripts/frontier <map number> --claim` from this skill's directory (use its absolute path): it assigns you the first frontier ticket and prints it, or prints `null` when nothing is takeable. On another tracker, take the first frontier ticket as the tracker doc describes and assign it to yourself.
3. Resolve it as the type its `wayfinder:<type>` label names (see [Ticket Types](#ticket-types)). Read the label, not just the body: the body never states the type. **Zoom as needed**: fetch the full body of any related or closed ticket on demand; use the skills the `## Notes` block names. If in doubt, use `zae:grilling` and `zae:domain-modeling`. Glossary terms, ADRs and research notes go on the map's **exploration branch** (named in its Notes), never the default branch: work in a checkout of it, commit with the ticket's title in the message, pull with rebase, and push.

   **When the work of the ticket you hold grows** (another prototype round, a wider research question), read the map's other open tickets before you go on. Link each one whose answer waits on what the new work will show as blocked by yours. Only the link takes a ticket off the frontier: a comment or a reply that says "better taken after" leaves it on offer to the next session. A ticket that shares a subject with the new work but waits on nothing in it stays free. Tell the caller which tickets you linked.
4. Record the resolution: post the answer as a **resolution comment**, linking the ticket's commit on the exploration branch if it made one, **close** the issue, and **add a context pointer** under the map's `## Decisions so far` heading.
5. Add newly-surfaced tickets (create-then-wire, in the map's milestone), each with a **Serves** line quoting the Destination and `Found on: #<this ticket>`; graduate any fog the answer has made specifiable, clearing each graduated patch from **Not yet specified** so it lives only as its new ticket. If the answer reveals that a ticket (this one or another) sits beyond the destination, **rule it out of scope** rather than resolving it on the route. If it turns up new work past the destination, ask the owner as [Out of scope](#out-of-scope) says, and open no ticket for it until they answer. If the decision invalidates other parts of the map, update or delete those tickets.

The user may run unblocked tickets in parallel, so expect other sessions to be editing the tracker, and pushing to the exploration branch, concurrently.

A map without an exploration branch (charted before this rule) gets one the first time a session has a proposal to commit: open it as in step 4 of [Chart the map](#chart-the-map).
