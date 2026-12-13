# ADR Format

ADRs live in `docs/adr/`, named by the effort they belong to: `<milestone>-<nnn>-<slug>.md`, for example `0007-001-money-is-decimal.md`. In prose and links, call it ADR-0007-001. See [Naming](#naming).

Create the `docs/adr/` directory lazily: only when the first ADR is needed.

## Template

```md
# {Short title of the decision}

Status: Proposed

{1-3 sentences: what's the context, what did we decide, and why.}
```

That's it. An ADR can be a single paragraph. The value is in recording *that* a decision was made and *why*, not in filling out sections.

## Optional sections

Only include these when they add genuine value. Most ADRs won't need them.

- **Considered Options**: only when the rejected alternatives are worth remembering
- **Consequences**: only when non-obvious downstream effects need to be called out

## When a decision changes

The code says _what_ the app does, and stays the source of truth for it. An ADR adds _why_. When the code moves on from an Accepted ADR, write a new ADR for the new decision, list the old approach in its Considered Options ("we did this, and dropped it, because..."), and delete the old ADR. Git keeps it. Also delete any ADR that fails the bar below.

## Naming

`<milestone>` is the number of the GitHub milestone of the effort the decision belongs to, four digits: the milestone of the map, spec or ticket you are working on (`gh issue view <n> --json milestone --jq .milestone.number`). Use `0000` when the work is in no milestone, or the tracker has none.

`<nnn>` counts within that milestone, three digits: scan `docs/adr/` for the highest `<milestone>-<nnn>` and add one. Two efforts never share a milestone, so ADRs from efforts in flight at the same time never collide, and none is renumbered when they land, in any order. Two unmerged branches can both pick the same `0000` number; the one that rebases second takes the next free one and fixes its links.

`<slug>` is about six words, lowercase and hyphenated, naming the decision: `money-is-decimal`, not the whole decision spelled out. The title is the decision as a short statement, about twelve words, and the slug is not a copy of it; the reasons and the detail go in the body. Keep to both even when the ADRs already in the repo have long, sentence-length names: those names grew one ADR at a time, and copying them makes the next one longer.

ADRs already in a repo under other names (`0001-slug.md`) keep them. Link ADRs by their full file name, so both kinds sit side by side.

## Status

Every ADR carries a `Status:` line under its title:

- **Proposed**: decided, not yet built. Planning (`grill-with-docs`, a wayfinder grilling ticket) writes ADRs Proposed. Whoever builds the work it is for follows it.
- **Accepted**: built. The pull request that puts the decision into practice sets it, in the same change as the code: for a spec, once its last ticket lands and before the review. An ADR written alongside the code that implements it starts Accepted.

A Proposed ADR whose work is dropped before it is built is deleted, like any ADR the code no longer bears out (see When a decision changes). Git keeps it; a reason worth keeping goes in the comment that closes the work, or in the Considered Options of the ADR that replaces it. The steps are in [SKILL.md](./SKILL.md), "When planned work is dropped".

## When to offer an ADR

All three of these must be true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will look at the code and wonder "why on earth did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If a decision is easy to reverse, skip it: you'll just reverse it. If it's not surprising, nobody will wonder why. If there was no real alternative, there's nothing to record beyond "we did the obvious thing."

### What qualifies

- **Architectural shape.** "We're using a monorepo." "The write model is event-sourced, the read model is projected into Postgres."
- **Integration patterns between contexts.** "Ordering and Billing communicate via domain events, not synchronous HTTP."
- **Technology choices that carry lock-in.** Database, message bus, auth provider, deployment target. Not every library: just the ones that would take a quarter to swap out.
- **Boundary and scope decisions.** "Customer data is owned by the Customer context; other contexts reference it by ID only." The explicit no-s are as valuable as the yes-s.
- **Deliberate deviations from the obvious path.** "We're using manual SQL instead of an ORM because X." Anything where a reasonable reader would assume the opposite. These stop the next engineer from "fixing" something that was deliberate.
- **Constraints not visible in the code.** "We can't use AWS because of compliance requirements." "Response times must be under 200ms because of the partner API contract."
- **Rejected alternatives when the rejection is non-obvious.** If you considered GraphQL and picked REST for subtle reasons, record it; otherwise someone will suggest GraphQL again in six months.
