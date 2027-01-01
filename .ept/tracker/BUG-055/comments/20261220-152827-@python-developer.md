Subject: Frozen recovery candidate and review hold
Created: 2026-12-20T15:28:27
Updated: 2026-12-20T15:28:27
---
## Frozen candidate
`fa2ba290` in `.ept/tmp/bug055_tracker_transition` (parent `1f79b5f6`). Engine fix, documented bounded recovery CLI, persisted `get` readback, attempt-first atomic ticket replacement, serialized maintenance-window procedure, and negative/fault tests. Full tracker suite 458 passed on Python 3.11.9; CRLF-aware diff check passed.

## Hold
Independent Tech Lead and QA review remain. Do not invoke recovery on DEV-STORY-099 or close QUESTION-256 until review and serialized window are approved. Current story/Question statuses and prior QA evidence unchanged. Process crash after audit attempt but before replacement leaves unchanged ticket; after replacement leaves attempt record plus pending target. Power-loss durability is unclaimed.
