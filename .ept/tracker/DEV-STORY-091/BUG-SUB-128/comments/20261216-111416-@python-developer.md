Subject: Isolated fix ready for source review
Created: 2026-12-16T11:14:16
Updated: 2026-12-16T11:14:16
---
### Fix and verification
Commit c36ece48aecb9e40096d372b9a0f020c69d69918, parent ab459c8459367b802c53bcf6ef4eebc5307fda57, changes the two guide URL fragments to L62-L80 and L139-L162. Pinned upstream raw responses were HTTP 200 with QA-matching SHA-256 values 293d5870... and 9cf5fcb8.... No raw page bytes retained. Guide SHA-256 is e9af678e759d49ea76ace6d4767ae14b42c33bd5c9deffaf7c714ff9b5f4bead; both Widget V2 operation behavior hashes in the current authoring register match. Added a focused regression binding fragments and both rows. SDK 1.101.0 overlay: 935 tests passed across test_offline_rest_091.py and test_offline_rest_catalog.py. Ruff and CRLF-aware diff check passed. The first run with installed SDK 1.102.0 failed 97 unrelated version-sensitive cases; rerun with pinned SDK was green. OWASP self-review: URLs stay pinned to the same public source commit; no new input, network path, secret, or access-control behavior.
### Review boundary
Independent Tech Lead source review and QA audit recheck remain pending. QA owns offline-knowledge-audit.json; its URL rows and tree hashes are intentionally untouched. No formal case credit or historical verdict changed. Measured work interval 11:12-11:14 Europe/Sofia, about 0.03 h; any earlier ticket history excluded.
