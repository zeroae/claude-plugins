# when the importer drops a row (notes, put this in CLAUDE.md so the agent does it)

- the import skips rows it cannot read and says nothing. whenever you run an import for me, count bank rows vs ledger rows
- if some are missing do NOT fix importer.py on your own, I want to see them first
- open one issue per missing row, `gh issue create`. title: date and amount exactly like the bank wrote them. body: the bank file name, the raw row, and why you think it was dropped
- then tell me in the chat: how many rows, the issue numbers, and whether the month can still be closed (it cannot while one is open)
- add the row by hand only when I say so
