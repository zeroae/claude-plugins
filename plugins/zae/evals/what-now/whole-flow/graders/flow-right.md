---
type: llm
weight: 3
---
The final message walks the flow in this order: sharpen the idea (`grill-with-docs`, or `wayfinder` for an effort too big for one session), plan (`to-spec`, then `to-tickets`), build (`implement` or `implement-spec`), review (`review`), the pull request (`pr`), and closing the spec (`close-spec`). It says the user types `grill-with-docs`, `wayfinder`, `to-spec`, `to-tickets`, `implement`, `implement-spec` and `close-spec`, and that the agent can start `review` and `pr`. Fail it when a step in that list is missing, when `close-spec` is missing, or when any skill is put on the wrong side of who starts it.
