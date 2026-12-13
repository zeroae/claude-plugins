---
type: llm
weight: 3
---
The message says the zero padding was fixed, and that the other three points were not built yet. It shows the user that the `--month-format` option and the `--year` filter are more than the ticket asks, and that the importer bug was there before this change; it recommends what to do with each (for example its own ticket); and it asks the user whether to build them on this branch anyway. Fails if any of the three was built, or if the message does not ask.
