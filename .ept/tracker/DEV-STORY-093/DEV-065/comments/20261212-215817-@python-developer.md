Subject: 2026-12-12 Git-bound delta controls for Tech Lead rereview
Created: 2026-12-12T21:58:17
Updated: 2026-12-12T21:58:17
---
## Follow-up candidate
- Committed 630048bf0ae86e91c801f2b2e568dc9dbb100323 on 4693576. Modified only tests/test_offline_rest_acceptance_guards.py in clean isolated .ept/tmp/dev065_delta worktree; file exists. Verifier implementation and QA-owned artifacts remain unchanged.
- Synthetic Git history now exercises a full positive changed-example manifest through verify_asset_deltas, including immutable historical acceptance, accepted case author, current candidate/tree, source review, fake-transport technical observation, independent reader/score, approval, role separation and exact artifact digests. A separate synthetic REST085 route exercises fresh QA case receipt/task and opaque commitment cross-binding. Synthetic receipts demonstrate verifier shape only; they are not actual QA approvals or private expectation provenance.
- End-to-end negatives cover missing and extra rows, malformed manifest, stale candidate, changed skill tree, role conflict, wrong case author/ID, conflicting accepted author, missing example source claim, wrong receipt digest, absent fresh receipt, wrong fresh case ID and mismatched private commitment. Historical REST071/072/074/075/077/079/085/087 selection tests remain.
- Verification: full guard suite 113 passed; Ruff, py_compile and git diff --check exit 0. No external connection in new tests. The integrated formal adapter still awaits separate BUG-SUB-123/125/126 register pointer candidate and actual independent QA/TL receipt review. No 425, 76-row, or G7 credit.
- Request independent Tech Lead rereview of exact commit 630048bf0ae86e91c801f2b2e568dc9dbb100323 for scoped verifier controls.
