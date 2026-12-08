Subject: Root cause and frozen comparator candidate
Created: 2026-12-01T03:10:53
Updated: 2026-12-01T03:10:53
---
## 2026-12-01 fix evidence

- Root cause: revision 7 checks exact result_type TableResponse. SDK 1.101.0 ArrowTableResponse inherits TableResponse; v2 OP24 sync and async ordinary each returned valid Arrow schema and row after one GET with closed response.
- Isolated candidate: .ept/tmp/rest089_bug073_074_candidate/full_runner_v3.py SHA-256 1902172a0654fd77a0f01b5352df3042b3f5072228773f4c6430f617b5d6de6f. It accepts only TableResponse or ArrowTableResponse and checks schema, rows, request and closure. Flow manifest SHA-256 700e9690a1afd64fcc5d5d108eee8e1a0ef412d65be12272331a211342a5dab7.
- Regression: preserved v2 OP24 sync/async observations accepted; 10 wrong type, schema, row, request and closure controls rejected. Candidate preflight and original revision 7 binding PASS. Python -O comparator import rejected. Frozen v2 SHA-256 21e9a587bc402aa0711af41f9291069b481e94ad5eeb0e21442441113d9bee9a unchanged.
- OWASP review: no network or credential changes; no new user input execution; strict type and payload checks retained. Independent Tech Lead review and QA retest pending.
