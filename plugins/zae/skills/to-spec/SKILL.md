---
name: to-spec
description: "Turn the current conversation, or a finished wayfinder map, into specs on the project issue tracker, one per deliverable unit: each a thin slice that can merge on its own and gives the user something to use. No interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context (or a wayfinder map, when one is named) and codebase understanding and produces specs: one per **deliverable unit** of the destination. Do NOT interview the user; just synthesize what you already know.

The issue tracker and triage labels are described in the SessionStart context zae's hook adds, or in `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md`.

## Deliverable units

A destination is usually too big to merge as one piece. Cut it into units, each its own spec, built by one `implement-spec` run into one pull request. Each unit:

- **Stands alone on the main branch.** Merged by itself, it leaves the program working: tests green, and nothing half-wired that a user can reach.
- **Delivers something.** A user can run it, use it or see it. A unit is a thin slice through every layer it needs; a layer on its own ("the schema", "parse the config file", "the API client") is not a unit.
- **Fits one pull request** that can be reviewed in one sitting. When in doubt, cut more and smaller units.

The first unit is the smallest one that delivers something real. Each later unit builds on what the earlier ones put on the main branch, and says so with a blocking link. A destination small enough for one pull request is one unit, and gets one spec.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. When a wayfinder map was named, read it: its Destination, its Decisions so far (zoom into a decision's ticket when the gist is not enough), and its Out of scope. Use the project's domain glossary vocabulary throughout the specs, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

3. Cut the destination into deliverable units (above). Give each a short title saying what it delivers, and order them.

Check with the user, in one question, that the seams and the cut match their expectations: list the units in order, one line each on what a user gets from it. If the user has already said not to check, go straight on.

4. Find the effort's milestone: the map's milestone (wayfinder opens one with every map), or the one the conversation's work is already in. Only when there is none, open one named after the destination, in plain words (no number or prefix): `gh api repos/{owner}/{repo}/milestones -f title="<destination>"`. On a tracker without milestones, keep the units together the way the tracker groups work (for example, numbered folders under the effort's folder).

5. Write one spec per unit using the template below, then publish each to the project issue tracker, in order, in the milestone (`gh issue create --milestone "<title>" ...`). Apply the `ready-for-agent` triage label - no need for additional triage. Then, in a second pass once every spec has its number, link each unit as blocked by the units it builds on, with the tracker's native blocking, and fill in the real numbers wherever a spec names another.

6. If the specs came from a wayfinder map, link the map from each spec's Further Notes, then close the map with a comment listing the specs in order.

7. Report the units in order, each with its link and one line on what it delivers.

<spec-template>

## Delivers

One or two sentences: what a user can do once this unit is merged that they could not before. Then "Builds on: <earlier units>", or "Builds on: nothing" for the first.

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of this unit's user stories, and only this unit's. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of what this unit delivers.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec. Name each later unit and the part of the destination it covers, so nobody builds it here.

## Further Notes

Any further notes about the feature.

</spec-template>
