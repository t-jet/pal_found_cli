Subject: Isolated CLI recovery result
Created: 2026-12-20T15:39:11
Updated: 2026-12-20T15:39:11
---
## Candidate
Commit `edda3c15` adds real subprocess CLI integration fixture using `EPT_TRACKER_ROOT_PATH` with synthetic DEV-STORY-099, closed QA, Canceled DEVOPS, active QUESTION-256 Blocks+Question links. It invokes documented `recover-stage` from the candidate `.ept/resources/skills/tracking-system/references/REFERENCE.md`, reads Blocked/prior Deployment through CLI `get`, proves exact ticket-byte preservation apart from prior status, sees ATTEMPT comment, rejects duplicate and closes the Question through normal CLI to restore Deployment. Published main reference has not yet been changed; no live store was touched.

## Verification
Focused isolated CLI test passed. Full tracker suite 465 passed on Python 3.11.9; CRLF-aware diff check passed. Independent Tech Lead and QA rereview pending; no live recovery.
