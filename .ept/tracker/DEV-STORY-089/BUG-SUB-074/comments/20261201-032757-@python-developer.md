Subject: A08 and A09 v4 candidate
Created: 2026-12-01T03:27:57
Updated: 2026-12-01T03:27:57
---
## 2026-12-01 scoped correction

- QA v3 A08 exposed two public/assessor mismatches: local_heading used a qualified page H1 without #, and seven linked core symbols were absent from the assessor 541-definition set. V4 accepts qualified H1 or reader-relative path#anchor for the 541 known definitions plus those exact seven core symbols. Each row resolves to a hash-bound staged reader page with matching H1. Public prompt states the accepted heading format. Wrong symbol, heading and page controls reject.
- QA independently reconciled A09: 4,371 files, 30,819 local links including two same-page links and 15 valid anchors; zero missing. V4 releases A09 against frozen public manifest SHA-256 5a9647bb02ac8347b9fdf1949747ef9e23391a26fc6249e1ff098fe5cf39421d and two reviewed page hashes. Off-by-one, missing and incomplete leaf controls reject.
- Candidate flow SHA-256 0e42c892b1c065882cbeef1827036e530e9d9340e5f0e164944fff1c69cf77f3; runner SHA-256 03fed270693249ea69ea6bc4cda9d34c6c181d730e3c47ff27b2355432313d5b; public prompt SHA-256 799cacc20345e75a47074b2cdd55957b3738cb679af8f8cb690723a5d95c6326. Preflight and 29 annex adverse controls PASS; 294 rubric dimensions retained. No reader edits or formal collect. Independent Tech Lead review pending.
