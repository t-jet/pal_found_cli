Subject: QA76 held formal evidence candidate
Created: 2026-12-05T01:35:46
Updated: 2026-12-05T01:35:46
---
## 2026-12-05 evidence reconciliation
Built isolated candidates under .ept/tmp/feature015_dev065_qa76_candidate. No repository files, QA originals, acceptance register, or release ledger changed. Rebuilt 76 exact partition IDs against a21a3be QA revision, frozen SDK 1.101.0 source modules, partition register, authoring ledger, and original QA artifacts. Source module hashes, reviewed behavior/example Git blobs, and artifact bytes match recorded digests. REST091 committed comparison has 29 PASS rows and 309-symbol closure with zero reported failures.

- REST081: 22 IDs, historical offline PASS. At release candidate 2d312715, zero behavior/example hash drift. Held manifest SHA-256 7d6c2b8da9751833d79880f8020092e4d78cc2c0116d9b08869843fa5d21332a.
- REST083: 25 IDs, historical offline PASS. At 2d312715, zero asset drift. Held manifest SHA-256 efe5a2bc7fc8d38565d0b0a89fee41287bdbe953abdb0a1defa0cc8adf3cf6f8.
- REST091: 29 IDs, historical offline PASS. At 2d312715, 20 guide bindings changed: MediaSet.md 19 IDs and WidgetSet.md 1 ID; examples unchanged. Held manifest SHA-256 9fdcc5cb985664a29a7d4ab05d28c7c11e2fec92809bf94d2e0dc2852bcea262.

TESTEXEC-080/081/084 identify QA executor and blind reader only as qa-engineer. No contemporaneous named reader identity proves separation; distinct tech-lead review is recorded. All three current formal verdicts remain HOLD pending QA identity attestation from contemporaneous records or fresh named blind readers. REST091 additionally needs scoped current-guide source and reader rebind with independent review. Earlier PASS stays scoped to a21a3be. Synthetic transport and public network denial prove no live tenant effects.

Files created: build_candidate.py, verify_candidate.py, rest081-formal-qa-held.json, rest083-formal-qa-held.json, rest091-formal-qa-held.json, all under isolated candidate directory. Rebuild verifier passed 76 IDs and 30 tamper controls; both scripts parsed by AST. No code promotion, ticket transition, or 337/425 acceptance claim. OWASP check: read-only Git/SDK/artifact inputs, no network dispatch, secrets, or permission changes.
