Subject: Neutral fixture leak regression
Created: 2026-12-12T21:43:03
Updated: 2026-12-12T21:43:03
---
## Controls
- Candidate `b6814893d113680e0f19b0d9bbcf33a87c554f82`: synthetic public `context.txt` is approved by exact source path and SHA-256 in an external manifest. Replacing it with neutral-name private bytes containing `PRIVATE_ORACLE_SENTINEL` is rejected before task creation; missing approval and nested JSON `expected` also reject.
- Full owned acceptance and guard suite: 47 passed. Ruff and Python compile passed. No external connections or reader run. Independent code and QA rereview requested; ticket remains In Progress.
