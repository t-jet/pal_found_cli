Subject: Integrated six reviewed Build delta rows
Created: 2026-12-16T13:01:02
Updated: 2026-12-16T13:01:02
---
## Candidate
- Clean a7 successor 86c9ea582d4433ac0ca20d0e5f1348c7f2ed13f5; tree f5003d4072836ed12b0ad4044ef3fd3686246e60.
- Added maintainer/evidence/rest-current-asset-deltas/build/F075-10..15.* from independently reviewed 101d1cf, 412cc32, ed4f75a, plus manifest.json SHA-256 8dc52aa322df2b2096a40c8bc1a6b930498c343533fb49040fdbe549eed63bf4. Only public evidence in this branch; F07515 whole snippet remains unexecuted.
## Verification
- Full formal_domains.py at exact HEAD verified eight historical partitions (261 operation IDs), 337 candidate blobs, and six current asset delta receipts. Exit 1 afterward on missing formal contract supplements for 14 accepted changed contract IDs. No delta row error.
- Integration clean, no cherry-pick conflict; CRLF-aware diff check passed. Formal aggregate and G7 remain pending independent review and contract supplements.
