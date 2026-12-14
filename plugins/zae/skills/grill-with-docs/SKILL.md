---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.
disable-model-invocation: true
---

Call the Skill tool twice, for "grilling" and "domain-modeling".

## Where the docs go

Glossary terms and ADRs for work not built yet are **proposals**: the idea may still be dropped. They wait on a branch, and reach the default branch with the code that uses them. Before writing the first one, look at where you are:

- **On a branch already** (a map's exploration branch `wayfinder/<n>`, or a spec's branch): write them there, commit and push.
- **On the default branch, and the interview is about new work**: first open the effort's milestone (the tracker doc's milestone operation). Its title is a short name for the effort: a few words, at most 40 characters, with no number or prefix. What the work is to achieve, as a sentence, is the milestone's description. Then make a branch `grill/<slug>` from the default branch, commit the first proposal, push, and open a draft pull request from it into the default branch, in the milestone and assigned to you (the tracker doc says how). Keep committing and pushing there as the docs change. ADRs take the milestone's number and are written `Status: Proposed`.
- **The interview only records what the code already does**: write on the current branch as usual. ADRs use `0000` and start `Status: Accepted`.

When the interview ends, say which branch and draft pull request hold the proposals. The first spec built from the idea takes the branch on from there.
