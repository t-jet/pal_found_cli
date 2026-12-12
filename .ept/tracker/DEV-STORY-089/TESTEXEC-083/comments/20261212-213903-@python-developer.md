Subject: 2026-12-12 BUG115 missing-EOF control corrected
Created: 2026-12-12T21:39:03
Updated: 2026-12-12T21:39:03
---
## Developer handoff
BUG115 comment 20261212-213856-@python-developer binds corrected nonexecuting test SHA-256 fda207057c0efe976503bc64845a53e5c6f681438a0d5091572bbb4b8af49aa4 and local commit c286175d530078101bbd3ee96d5ce12ff3e8a1c2. Future bounded wait now rejects absent EOF after valid frames; paired observed empty EOF succeeds. Three focused and 18 total static tests PASS; Ruff PASS. Existing reviewed V2 source and receipts unchanged. Independent TL rereview and QA frozen controls remain; no worker/reader run or formal credit.
