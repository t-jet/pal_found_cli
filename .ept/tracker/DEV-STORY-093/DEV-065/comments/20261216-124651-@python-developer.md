Subject: F07513/14 a7 approvals and scoped delta rows
Created: 2026-12-16T12:46:51
Updated: 2026-12-16T12:46:51
---
## Scoped evidence
- Commit 412cc32 on b719e91 adds F07513/14 approval JSON and per-ID delta-row JSON only, four files under maintainer/evidence/rest-current-asset-deltas/build/. Files verified in the clean Git worktree.
- Approval SHA-256: F13 baafe5ff, F14 18122829. Rows: F13 f4ca415d, F14 0de6838d. Each approval binds its three exact receipts and Tech Lead TESTEXEC-063:20261216-124449-@tech-lead or 124459-@tech-lead, with Architect conjunction review 124301.
- Scoped formal_domains.verify_delta_row passed for both rows together at 412cc32 with a shared unique-path set. CRLF-aware git diff --cached --check exited 0. Independent row review pending; no six-ID root manifest, formal operation or G7 credit.
