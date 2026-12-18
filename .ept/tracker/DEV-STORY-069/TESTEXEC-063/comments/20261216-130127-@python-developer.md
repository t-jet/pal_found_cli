Subject: Build six-row integration readback
Created: 2026-12-16T13:01:27
Updated: 2026-12-16T13:01:27
---
## Candidate
- DEV-065 integration: 86c9ea582d4433ac0ca20d0e5f1348c7f2ed13f5, tree f5003d4072836ed12b0ad4044ef3fd3686246e60, six-row manifest SHA-256 8dc52aa322df2b2096a40c8bc1a6b930498c343533fb49040fdbe549eed63bf4.
## Verification
- `python -B tests/fixtures/offline/rest-acceptance/formal_domains.py --repo . --revision 86c9ea582d4433ac0ca20d0e5f1348c7f2ed13f5`: eight historical partitions/261 IDs and 337 blobs verified; six current asset delta receipts verified; exit 1 at next missing 14 formal contract supplements. See DEV-065 comment 20261216-130102.
- Independent six-row aggregate review pending. No formal case/G7 credit.
