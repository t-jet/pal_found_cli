Subject: Q202 v30 projection guard and candidate mismatch
Created: 2026-12-16T10:52:46
Updated: 2026-12-16T10:52:46
---
## Scoped implementation
- Commit dcb634 in isolated .ept/tmp/d66v30, parent 5ffc073; only 	ests/test_offline_topic_acceptance.py changed. Guard checks 20-skill audit identity and exact file bytes, per-claim QA owner/review scope, bounded PASS origin and evidence pointer, and PENDING reason/owner. PASS remains source-only; no reader or tenant credit.
- OWASP self-review: path resolution stays inside skill root, reads local files only, no network/credentials or execution of fixture content.
## Verification and blocker
- Compile, Ruff, and diff check passed. In-memory diagnostic with current b459c8 candidate and rehashed audit rows passed guard; exactly two audit pages had stale hashes: Attachment.md and DevModeSettingsV2.md. This diagnostic did not change QA fixture or grant acceptance.
- Actual focused pytest fails as expected: QA xpected.json at 5ffc073 binds candidate/audit to 98c8bc6, while all 48 source records bind b459c8. Branches diverge. QA must integrate reviewed v30 blob onto selected candidate and rebind exact audit/claim bytes before this test can pass. Independent Tech Lead review requested for scoped guard; TESTCASE-065 remains blocked.
- No QA-owned files edited.
