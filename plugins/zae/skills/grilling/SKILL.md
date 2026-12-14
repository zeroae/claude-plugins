---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

**Who answers.** The **caller** is whoever started the session: the user, or an agent driving the work for them. Started by an agent, put the round in your reply and stop there until the answers arrive. Below, "the user" means the caller.

- **Make each question stand alone.** The caller may not have seen the session or the code. Each question says what is being decided, lists the options in words that need no earlier context, and gives your recommended answer with its reason. A fuller question is no reason for a shorter round: still ask the whole frontier.
- **Keep the owner's decisions for the owner.** When the caller, or a wayfinder map's Notes, names what only the owner may decide, mark each question that falls under it "for the owner", and no other question. An agent caller takes those to the owner; its own answer to one does not settle it.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

**One place for one thing.** When the code already shows or does something close to what a question is about, name it in the question, with where it is. Extending it and replacing it are always among the options. A second one beside it is an option only with its cost stated: two places to keep in step, and which of them a person should trust. Recommend one place, and say what happens to the other.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
