Subject: Merged recovery guard follow-up candidate
Created: 2026-12-28T17:17:24
Updated: 2026-12-28T17:17:24
---
## Cause and correction
Merged recovery selected every BUG-SUB child as a QA child requiring Closed. BUG-SUB-137 remains In Progress until live QA witnesses restoration, so reviewed recovery exited 1 before writing pending Deployment.

Isolated commit 9ca09486baa127bc83e06954ff79700158da2e62 descends from merged parent main 10dc2767. Only recovery.py and test_recovery.py changed. Missing-prior DEV-STORY-099 recovery now permits exact BUG-SUB-137 In Progress or Resolved while every other QA child remains Closed. It verifies exact child ID, type, parent and status before and after the audit comment. Generic recovery remains unchanged.

## Verification
- Focused recovery: 48 passed, exit 0.
- Full tracker suite: 499 passed, exit 0.
- Ruff both touched files and CRLF-aware diff check: exit 0.
- OWASP review: no network, credential, logging or access-control change. Exact identity and status checks fail closed; no unchecked user input path added.

No live retry, link removal, status change, or release claim. Independent technical and QA review pending.
