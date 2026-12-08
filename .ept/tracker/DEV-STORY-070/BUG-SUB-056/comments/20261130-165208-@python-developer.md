Subject: Reproduced release continuity bypass and fix plan
Created: 2026-11-30T16:52:08
Updated: 2026-11-30T16:52:08
---
## Reproduction and root cause
- Windows PowerShell, skills HEAD c5345041, frozen SDK 1.101.0. QA probe SHA-256 d12009fcc86d2b80d93433e00b544260e5f063dfe17dff4c8df40d61f8cec658 exits 0: baseline PASS; changed contract with refreshed bundle PASS; formal adapter not invoked.
- Release verify calls check_operations but never runs formal_domains.py. Ledger flags and mutable bundle digest cannot bind 261 historical formal contract hashes to current Git blobs.
## Fix plan
1. Invoke reviewed adapter with exact HEAD revision from release verifier; capture nonzero, import error, or missing adapter as release failure.
2. Add command-path regressions for unchanged baseline and changed contract, missing or invalid supplement, optimized Python, and adapter failure. Preserve 164 pending operations and 425 release threshold.
3. Run focused pytest, Ruff, mypy, compile, and diff checks; commit only release script and focused tests, then request independent Tech Lead review. No historical report or source-page edits.
