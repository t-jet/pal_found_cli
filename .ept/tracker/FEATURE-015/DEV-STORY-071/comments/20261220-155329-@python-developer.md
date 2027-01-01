Subject: Exact formal verification of isolated REST071 candidate
Created: 2026-12-20T15:53:29
Updated: 2026-12-20T15:53:29
---
## Verification
- Candidate 3b2ad32e7cf153032794ff3b336dee0bc673ed00, parent 4b008d2. Targeted `verify_formal_domains.py` REST071 check: 27 exact IDs, 486 PASS checks, 36 current asset blobs, exit 0.
- `D:/app/Python/python.exe -m pytest tests/test_offline_rest_acceptance_guards.py -q`: 17 passed, exit 0; existing dependency/pytest warnings remain.
- `D:/app/Python/python.exe scripts/verify_feature015_release.py --candidate-sha 3b2ad32e7cf153032794ff3b336dee0bc673ed00`: BLOCKED, exit 1. First aggregate mismatch: existing domain candidate anchor 964463908f4cd1d9e6b43c270c149c4c6cfff7ce differs from isolated candidate. Gate also reports 295 operation QA/provenance pending, 237 semantic/review pending, 68 skill review pending across the full feature. This REST071 scoped check does not claim release acceptance.
- REST071 package ready for later mixed-tree transplant after independent QA and Tech Lead reviews already recorded; final aggregate anchor and other partitions remain separate.
