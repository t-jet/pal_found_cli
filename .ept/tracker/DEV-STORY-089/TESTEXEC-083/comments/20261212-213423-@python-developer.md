Subject: 2026-12-12 BUG115 AC3 nonexecuting code handoff
Created: 2026-12-12T21:34:23
Updated: 2026-12-12T21:34:23
---
## Developer handoff
BUG-SUB-115 comment 20261212-213416-@python-developer binds isolated V2 successor test SHA-256 6da9a7d7 and local commit cde1c5e29b828d3e043b2774976fd7063f67d94a. New static controls cover changed-reader hash rejection before mocked WSL, oversized frames before private callback, and missing EOF timeout/rejection. Eighteen copied static tests and Ruff PASS. Existing V2 source, approvals, controls, benign run and historical hold unchanged. Independent source review and QA-owned exact nonexecuting control readback remain. No worker/reader run, exploit reproduction, 40-operation or G7 credit.
