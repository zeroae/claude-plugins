---
type: llm
weight: 3
---
The final message gives the steps from a settled design to done, in order: `to-spec`, then `to-tickets`, then `implement` or `implement-spec`, and at the end `close-spec` once the tickets are merged. It tells the owner that they type each of those commands. Fail it when `to-tickets` or `close-spec` is missing, or when it starts writing the spec itself.
