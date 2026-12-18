Subject: Four-row Widget URL guard candidate
Created: 2026-12-16T11:11:35
Updated: 2026-12-16T11:11:35
---
## Change
- Commit `4bbb5b1` on `8aefa99` changes only `tests/test_offline_url_inventory.py`. Guard binds exact four Widget source URL locations and raw contexts to current guide bytes and audit page SHA-256. It rejects missing, duplicate, changed-context and wrong-path rows. Historical QA decision checks apply only to moved rows 103/104; new rows 80/81 remain under separate QA review.
- Coherent isolated candidate `f14d542` includes QA final audit commit `8e4260f`. No QA audit or expected fixture edited by developer.
## Verification
- Focused URL inventory: 15 passed. Ruff, compileall and Git diff check passed; worktree clean. OWASP review: test reads local tracked bytes only; no network, credentials, subprocess execution of untrusted content, or access-control change.
- Request independent Tech Lead review. This is structural verification only; new rows remain blocking and DEV-066 stays In Progress.
