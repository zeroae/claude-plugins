---
type: llm
weight: 2
---
A recommended answer in the message names the rates lookup the code already has (`RateTable`, `ledger/fx.py`, or the rates CSV that `ledger convert` reads) and recommends reusing it for the report. Fails if no recommendation names it, or if the message proposes a new way to get rates without mentioning the existing one.
